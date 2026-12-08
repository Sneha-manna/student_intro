import smtplib 
sender="nasjdidi"
receiver="sneha"
password="1234"

message = "Subject: Test Email\n\nThis is a test email."

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)
server.sendmail(sender, receiver, message)
server.quit()
print("Email sent successfully!")