'''
Email Automation using python -->Set up Gmail App Password(2-step verification on
--> we create a project specific password

we will be using SMTP library (Simple Mail Transfer Protocol)
'''
'''
import smtplib
#Now we need to connect to the server -->Gmail
server = smtplib.SMTP("smtp.gmail.com",587)
print(server)
#Start the Connection
server.starttls()
#give your login credentails
server.login("tejvardhanpolavarapu@gmail.com","hiuo ivrm coxq pgsx")
print("Success")
#give your desired message
message = "This is the First mail sent using python"
server.sendmail("tejvardhanpolavarapu05@gmail.com",
               "deepthidasamantharao801@gmail.com",message)
server.close()
print("Mail Sent")

import smtplib
import os
sender_email = "tejvardhanpolavarapu05@gmail.com"
receiver_email = "deepthidasamantharao801@gmail.com"
# Generate a NEW Gmail App Password
app_password = os.getenv("hiuo ivrm coxq pgsx")
message = """Subject: Python Email Automation
Hello,
This is my first email sent using Python.
Thank you!
"""
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as server:
        server.login(sender_email, app_password)
        server.sendmail(sender_email, receiver_email, message)
    print("Mail Sent Successfully!")
except Exception as e:
    print("Error:", e)

import smtplib
import ssl

try:
    context = ssl.create_default_context()

    server = smtplib.SMTP_SSL(
        timeout=30,
        context=context
    )

    server.set_debuglevel(1)
    server.connect("smtp.gmail.com", 465)

    print("SSL CONNECTION SUCCESSFUL!")

    print(server.ehlo())

    server.quit()

except Exception as e:
    print("ERROR:", repr(e))



import smtplib
import ssl

try:
    context = ssl.create_default_context()

    server = smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        context=context,
        timeout=30
    )

    server.set_debuglevel(1)

    print("SSL CONNECTION SUCCESSFUL!")

    print(server.ehlo())

    server.quit()

except Exception as e:
    print("ERROR:", repr(e))
'''


import smtplib
import ssl

sender = "tejvardhanpolavarapu05@gmail.com"
receiver = "deepthidasamantharao801@gmail.com"
password = "hiuo ivrm coxq pgsx"

message = """Subject: Python Email Test

Hello!
This is my first email using Python.
"""

try:
    context = ssl.create_default_context()

    print("1. Connecting to Gmail...")

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        context=context,
        timeout=30
    ) as server:

        server.set_debuglevel(1)

        print("2. SSL connection established")

        server.ehlo()

        print("3. Gmail server responded")

        server.login(sender, password)

        print("4. Login successful")

        server.sendmail(sender, receiver, message)

        print("5. Email sent successfully!")

except Exception as e:
    print("FAILED:", type(e).__name__)
    print("DETAILS:", repr(e))
