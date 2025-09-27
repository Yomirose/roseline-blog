from flask import Flask, render_template, request
import requests
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

my_email = os.environ["SENDER_EMAIL_ENV"]
receiver_email = os.environ["RECEIVER_EMAIL_ENV"]
password = os.environ["SENDER_PASSWORD_ENV"]

app = Flask(__name__)

blog_url = "https://api.npoint.io/c37f21ee879ab2a0e5b8"
blog_response = requests.get(blog_url)
all_posts = blog_response.json()
# print(all_posts)

@app.route("/")
def home():
    return render_template("index.html", blogs=all_posts)

@app.route("/about")
def about():
    return  render_template("about.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"],
        email = request.form["email"],
        phone = request.form["phone"],
        message = request.form["message"]
        # Email sending function
        send_email(name, email, phone, message)
        return render_template("contact.html", msg_sent=True)
    return render_template("contact.html", msg_sent=False)

def send_email(name, email, phone, message):
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=receiver_email,
            msg=f"Subject:Contact\n\n"
                f"Name: {name}\n"
                f"Email: {email}\n"
                f"Phone: {phone}\n"
                f" Message: {message}"
        )

@app.route("/post/<int:index>")
def post(index):
    requested_post = None
    for section  in all_posts["sections"]:
        if section["id"] == index:
            requested_post = section
            break
    return render_template("post.html", blog=requested_post)



if __name__ == "__main__":
    app.run(debug=True)
