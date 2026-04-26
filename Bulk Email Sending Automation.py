# Bulk Email Sending Automation Using Python (using built-in library)

import smtplib

# Sender details
sender_email = "karthikeyankarthik8925@gmail.com"
sender_password = "karthi8925"   # Use App Password for Gmail

# Receiver email list
receivers = [
    "person1@example.com",
    "person2@example.com",
    "person3@example.com"
]

# Subject and message
subject = "Bulk Email Automation"
message = "Hello,\n\nThis is a bulk email sent using Python.\n\nThank you."

try:
    # Connect to SMTP server
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, sender_password)

    # Send email to each receiver
    for email in receivers:
        full_message = f"Subject: {subject}\n\n{message}"
        server.sendmail(sender_email, email, full_message)
        print("Email sent to:", email)

    server.quit()
    print("All emails sent successfully!")

except Exception as e:
    print("Error:", e)