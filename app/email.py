from fastapi_mail import FastMail, MessageSchema, ConnectionConfig

conf = ConnectionConfig(
    MAIL_USERNAME="your_email@gmail.com",
    MAIL_PASSWORD="app_password",
    MAIL_FROM="Hospital <your_email@gmail.com>",
    MAIL_SERVER="smtp.gmail.com",
    MAIL_PORT=587,
    MAIL_TLS=True,
    MAIL_SSL=False,
)

async def send_email(to: str, subject: str, body: str):
    message = MessageSchema(
        subject=subject,
        recipients=[to],
        body=body,
        subtype="plain"
    )
    fm = FastMail(conf)
    await fm.send_message(message)
