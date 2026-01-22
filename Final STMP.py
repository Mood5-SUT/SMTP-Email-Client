# pip install google-auth-oauthlib google-auth google-api-python-client



import socket
import ssl
import base64
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from email.mime.image import MIMEImage
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import os
import uuid
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


class EmailClientGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Email Sender")
        self.root.geometry("600x700")
        self.creds = None
        self.sender_email = None
        self.attachments = []
        
        # Initialize OAuth credentials
        try:
            self.creds = self.get_oauth_credentials()
            self.sender_email = self.get_sender_email(self.creds)
            self.setup_gui()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to initialize: {e}")
            self.root.destroy()

    def get_oauth_credentials(self):
        SCOPES = ['https://mail.google.com/']
        if os.path.exists('token.json'):
            os.remove('token.json')
        
        try:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
            with open('token.json', 'w') as token:
                token.write(creds.to_json())
            return creds
        except Exception as e:
            raise Exception(f"Error generating credentials: {e}")

    def get_sender_email(self, creds):
        try:
            service = build('gmail', 'v1', credentials=creds)
            profile = service.users().getProfile(userId='me').execute()
            email = profile.get('emailAddress')
            if not email:
                raise Exception("Failed to retrieve sender email from Gmail API")
            return email
        except Exception as e:
            raise Exception(f"Error fetching sender email: {e}")

    def setup_gui(self):
        # Sender email display
        tk.Label(self.root, text=f"Sender: {self.sender_email}").pack(pady=5)

        # Recipient email
        tk.Label(self.root, text="Recipient Email:").pack()
        self.recipient_entry = tk.Entry(self.root, width=50)
        self.recipient_entry.pack(pady=5)

        # Subject
        tk.Label(self.root, text="Subject:").pack()
        self.subject_entry = tk.Entry(self.root, width=50)
        self.subject_entry.pack(pady=5)

        # Email body
        tk.Label(self.root, text="Email Body:").pack()
        self.body_text = tk.Text(self.root, height=10, width=50)
        self.body_text.pack(pady=5)

        # Inline images checkbox
        self.inline_var = tk.BooleanVar()
        tk.Checkbutton(self.root, text="Display images inline", variable=self.inline_var).pack(pady=5)

        # Attachments listbox
        tk.Label(self.root, text="Attachments:").pack()
        self.attachments_listbox = tk.Listbox(self.root, height=5, width=50)
        self.attachments_listbox.pack(pady=5)

        # Buttons
        tk.Button(self.root, text="Add Attachment", command=self.add_attachment).pack(pady=5)
        tk.Button(self.root, text="Send Email", command=self.send_email).pack(pady=5)

    def add_attachment(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Supported files", "*.pdf;*.doc;*.docx;*.png;*.jpg;*.jpeg")]
        )
        if file_path:
            self.attachments.append(file_path)
            self.attachments_listbox.insert(tk.END, os.path.basename(file_path))

    def attach_file(self, msg, file_path, inline=False):
        if not os.path.exists(file_path):
            raise Exception(f"File not found: {file_path}")
        
        file_size = os.path.getsize(file_path)
        if file_size == 0:
            raise Exception(f"File is empty: {file_path}")
        
        filename = os.path.basename(file_path)
        file_extension = os.path.splitext(filename)[1].lower()

        mime_types = {
            '.pdf': 'application/pdf',
            '.doc': 'application/msword',
            '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            '.png': 'image/png',
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg'
        }

        if file_extension not in mime_types:
            raise Exception(f"Unsupported file type: {file_extension}")

        with open(file_path, 'rb') as f:
            file_data = f.read()

        if file_extension in ('.png', '.jpg', '.jpeg'):
            part = MIMEImage(file_data, name=filename)
            if inline:
                content_id = f"<{uuid.uuid4()}>"
                part.add_header('Content-ID', content_id)
                part.add_header('Content-Disposition', 'inline', filename=filename)
                return part, content_id
            else:
                part.add_header('Content-Disposition', f'attachment; filename="{filename}"')
        else:
            part = MIMEApplication(file_data, name=filename)
            part.add_header('Content-Disposition', f'attachment; filename="{filename}"')

        msg.attach(part)
        return part, None

    def receive_response(self, sock, buffer_size=1024):
        response = sock.recv(buffer_size).decode()
        return response

    def send_command(self, sock, command):
        if not command.endswith('\r\n'):
            command += '\r\n'
        sock.send(command.encode())

    def send_email(self):
        recipient_email = self.recipient_entry.get()
        subject = self.subject_entry.get()
        body = self.body_text.get("1.0", tk.END).strip()
        inline_images = self.inline_var.get()

        if not recipient_email or not subject or not body:
            messagebox.showerror("Error", "Please fill in all fields")
            return

        msg = MIMEMultipart()
        msg['Subject'] = subject
        msg['From'] = self.sender_email
        msg['To'] = recipient_email

        if inline_images and any(f.lower().endswith(('.png', '.jpg', '.jpeg')) for f in self.attachments):
            html_body = f"<p>{body}</p>"
            for file_path in self.attachments:
                if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
                    try:
                        _, content_id = self.attach_file(msg, file_path, inline=True)
                        if content_id:
                            html_body += f'<img src="cid:{content_id[1:-1]}" alt="{os.path.basename(file_path)}">'
                    except Exception as e:
                        messagebox.showerror("Error", f"Error attaching inline image {file_path}: {e}")
                        return
            msg.attach(MIMEText(html_body, 'html'))
        else:
            msg.attach(MIMEText(body, 'plain'))
            for file_path in self.attachments:
                try:
                    self.attach_file(msg, file_path, inline=False)
                except Exception as e:
                    messagebox.showerror("Error", f"Error attaching file {file_path}: {e}")
                    return

        email_content = msg.as_string()
        smtp_server = 'smtp.gmail.com'
        smtp_port = 587

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((smtp_server, smtp_port))

            response = self.receive_response(sock)
            if not response.startswith('220'):
                raise Exception(f"Unexpected server greeting: {response}")

            self.send_command(sock, 'EHLO localhost')
            response = self.receive_response(sock)
            if not response.startswith('250'):
                raise Exception(f"EHLO failed: {response}")

            self.send_command(sock, 'STARTTLS')
            response = self.receive_response(sock)
            if not response.startswith('220'):
                raise Exception(f"STARTTLS failed: {response}")

            context = ssl.create_default_context()
            sock = context.wrap_socket(sock, server_hostname=smtp_server)

            self.send_command(sock, 'EHLO localhost')
            response = self.receive_response(sock)
            if not response.startswith('250'):
                raise Exception(f"EHLO after STARTTLS failed: {response}")

            auth_string = f'user={self.sender_email}\x01auth=Bearer {self.creds.token}\x01\x01'
            auth_encoded = base64.b64encode(auth_string.encode()).decode()
            self.send_command(sock, f'AUTH XOAUTH2 {auth_encoded}')
            response = self.receive_response(sock)
            if not response.startswith('235'):
                raise Exception(f"Authentication failed: {response}")

            self.send_command(sock, f'MAIL FROM:<{self.sender_email}>')
            response = self.receive_response(sock)
            if not response.startswith('250'):
                raise Exception(f"MAIL FROM failed: {response}")

            self.send_command(sock, f'RCPT TO:<{recipient_email}>')
            response = self.receive_response(sock)
            if not response.startswith('250'):
                raise Exception(f"RCPT TO failed: {response}")

            self.send_command(sock, 'DATA')
            response = self.receive_response(sock)
            if not response.startswith('354'):
                raise Exception(f"DATA failed: {response}")

            self.send_command(sock, email_content + '\r\n.')
            response = self.receive_response(sock)
            if not response.startswith('250'):
                raise Exception(f"Message sending failed: {response}")

            self.send_command(sock, 'QUIT')
            response = self.receive_response(sock)
            if not response.startswith('221'):
                raise Exception(f"QUIT failed: {response}")

            messagebox.showinfo("Success", "Email sent successfully!")
            self.attachments = []
            self.attachments_listbox.delete(0, tk.END)
            self.recipient_entry.delete(0, tk.END)
            self.subject_entry.delete(0, tk.END)
            self.body_text.delete("1.0", tk.END)

        except Exception as e:
            error_msg = f"Error: {e}"
            if "Authentication failed" in str(e):
                error_msg += (
                    "\nPossible causes:"
                    f"\n- The sender email '{self.sender_email}' does not match the authenticated account or an authorized alias."
                    "\n- The OAuth token may be invalid or for a different account."
                    "\nTry the following:"
                    f"\n- Ensure you authenticate with the Google account for '{self.sender_email}' in the OAuth flow."
                    f"\n- Verify that '{self.sender_email}' is configured as an alias in Gmail settings if using a custom email."
                    "\n- Check that 'credentials.json' is valid and the Gmail API is enabled in Google Cloud Console."
                )
            messagebox.showerror("Error", error_msg)
        finally:
            sock.close()

def main():
    root = tk.Tk()
    app = EmailClientGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()