# 📧 OAuth 2.0 Gmail SMTP Email Client

A Python-based GUI email client that uses OAuth 2.0 authentication with Gmail API to send emails with attachments through direct SMTP protocol.

## 🚀 Features

- **OAuth 2.0 Authentication**: Secure login via Google OAuth
- **GUI Interface**: User-friendly Tkinter interface
- **Attachments Support**: Send PDF, DOC, DOCX, PNG, JPG, JPEG files
- **Inline Images**: Option to display images within email body
- **Error Handling**: Comprehensive error messages and validation
- **SMTP Protocol**: Direct socket communication with Gmail SMTP server

## 📋 Prerequisites

### **Python Version**: Python 3.7+
### **Required Libraries**:
```bash
pip install google-auth-oauthlib google-auth google-api-python-client
```

### **Google Cloud Setup**:
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable **Gmail API**
4. Create OAuth 2.0 credentials:
   - Application type: **Desktop app**
   - Download `credentials.json`
   - Place in same directory as script

## 🛠️ Installation

### **Step 1: Clone/Download**
```bash
git clone <repository-url>
# or download the script directly
```

### **Step 2: Install Dependencies**
```bash
pip install google-auth-oauthlib google-auth google-api-python-client
```

### **Step 3: Add Credentials**
Download `credentials.json` from Google Cloud Console and place it in the project directory.

### **Step 4: Run Application**
```bash
python email_client.py
```

## 📁 File Structure

```
email_client/
├── email_client.py          # Main application file
├── credentials.json         # Google OAuth credentials (user-provided)
├── token.json              # Auto-generated authentication token
└── requirements.txt        # Optional: Python dependencies
```

## 🎨 GUI Components

### **Main Window Includes**:
1. **Sender Email Display** - Shows authenticated email address
2. **Recipient Email Field** - Input for destination email
3. **Subject Field** - Email subject line
4. **Body Text Area** - Email message content
5. **Inline Images Checkbox** - Toggle for displaying images in email
6. **Attachments List** - Shows selected files
7. **Control Buttons**:
   - Add Attachment
   - Send Email

## 🔧 How It Works

### **Authentication Flow**:
1. Application reads `credentials.json`
2. Opens browser for Google OAuth consent
3. Stores token in `token.json` for future use
4. Retrieves authenticated user's email

### **Email Sending Process**:
1. Creates MIME email with attachments
2. Establishes socket connection to `smtp.gmail.com:587`
3. Performs SMTP handshake:
   ```
   EHLO → STARTTLS → EHLO → AUTH XOAUTH2 → MAIL FROM → RCPT TO → DATA → QUIT
   ```
4. Uses OAuth 2.0 token for authentication
5. Sends email through SMTP protocol

## 💻 Usage Instructions

### **1. First-Time Setup**:
- Run the application
- A browser window will open for Google authentication
- Login with your Google account
- Grant permission for the app to access Gmail
- The window will close automatically after authentication

### **2. Sending an Email**:
1. **Enter Recipient Email** - Full email address
2. **Add Subject** - Email subject line
3. **Write Email Body** - Type your message
4. **Add Attachments** (Optional):
   - Click "Add Attachment"
   - Select supported file types
5. **Inline Images** (Optional):
   - Check "Display images inline" for image attachments
6. **Send Email**:
   - Click "Send Email"
   - Wait for confirmation message

## ⚙️ Configuration

### **SMTP Settings** (Hardcoded):
```python
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
```

### **Supported File Types**:
- Documents: `.pdf`, `.doc`, `.docx`
- Images: `.png`, `.jpg`, `.jpeg`

### **Email Size Limits**:
- Gmail: 25MB total (including attachments)
- Images are base64 encoded, increasing size by ~33%

## 🐛 Troubleshooting

### **Common Issues & Solutions**:

#### **1. "Invalid credentials.json"**
```
Error: Error generating credentials: [details]
```
**Solution**:
- Re-download `credentials.json` from Google Cloud Console
- Ensure "Desktop app" is selected as application type
- Check that Gmail API is enabled

#### **2. "Authentication failed"**
```
Error: Authentication failed: 535-5.7.8
```
**Possible Causes**:
- Token expired (delete `token.json` to regenerate)
- Wrong Google account used
- Sender email doesn't match authenticated account

**Solution**:
```bash
rm token.json  # Delete old token
python email_client.py  # Re-authenticate
```

#### **3. "File not found" or "File is empty"**
**Solution**:
- Check file path exists
- Ensure file is not corrupted
- Verify file permissions

#### **4. "Unsupported file type"**
**Solution**:
- Convert file to supported format
- Use only: PDF, DOC, DOCX, PNG, JPG, JPEG

#### **5. "Recipient email rejected"**
**Solution**:
- Verify recipient email format
- Check if recipient exists
- Ensure email doesn't contain typos

## 🔒 Security Notes

### **OAuth 2.0 Security**:
- Never share `credentials.json` or `token.json`
- Tokens expire and require re-authentication
- Application only requests `https://mail.google.com/` scope

### **Data Privacy**:
- Emails sent through Google's secure SMTP servers
- Attachments are base64 encoded during transmission
- No email content stored locally

## 📈 Performance Tips

1. **Image Optimization**:
   - Resize large images before attaching
   - Use JPG instead of PNG for photos
   - Consider compressing files

2. **Multiple Attachments**:
   - Keep total size under 20MB for reliability
   - Attach fewer than 10 files per email

3. **Network Considerations**:
   - Ensure stable internet connection
   - SMTP may timeout on slow networks

## 🧪 Testing

### **Test Email Accounts**:
Use these for testing (replace with your own):
- Sender: Your authenticated Gmail account
- Recipient: Same account or test email

### **Testing Steps**:
1. Send email to yourself
2. Verify all attachments arrive
3. Check inline images display correctly
4. Test different file types

## 🚀 Future Enhancements

### **Planned Features**:
1. **Email Templates** - Predefined message formats
2. **Contact List** - Save frequent recipients
3. **Scheduled Sending** - Send emails at specific times
4. **Email Tracking** - Read receipts
5. **Bulk Email** - Send to multiple recipients
6. **Encryption** - PGP/GPG support
7. **Dark Mode** - UI theme options

### **Technical Improvements**:
1. Async email sending
2. Progress bar for large attachments
3. Email draft saving
4. Better error recovery
5. Logging system

## 📄 License

This project is for educational purposes. Commercial use may require additional Google API quotas.

## 📞 Support

### **Getting Help**:
1. **Google API Issues**: Google Cloud Console support
2. **Application Issues**: Check error messages carefully
3. **Network Issues**: Verify internet connectivity

### **Debug Mode**:
Add debug prints to `send_command()` and `receive_response()` functions:
```python
def send_command(self, sock, command):
    print(f"Sending: {command.strip()}")
    # ... existing code ...

def receive_response(self, sock, buffer_size=1024):
    response = sock.recv(buffer_size).decode()
    print(f"Received: {response.strip()}")
    return response
```

---

## 🎯 Quick Start Checklist

- [ ] Python 3.7+ installed
- [ ] Dependencies installed: `pip install ...`
- [ ] `credentials.json` in project folder
- [ ] Google account with Gmail access
- [ ] Test recipient email address
- [ ] Files to attach (optional)

## ⏱️ Estimated Setup Time: 10-15 minutes

1. **Google Cloud Setup**: 5 minutes
2. **Python Setup**: 2 minutes
3. **First Run/Authentication**: 3 minutes
4. **Testing**: 2 minutes

---

*Last Updated: 26-11-2025*  
*Version: 1.0.0*  
*Compatibility: Python 3.7+, Windows/macOS/Linux*
