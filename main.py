import smtplib
import datetime as dt
import csv
import random

MY_EMAIL= "Your Email"
MY_PASSWORD= "Your password"

today = dt.date.today()
this_month = today.month
this_day   = today.day

with open("birthdays.csv") as file :
    data  = csv.reader(file)
    next(data)
    for row in data :
        birthday_day = int(row[4])
        birthday_month = int(row[3])

        if birthday_month == this_month and birthday_day == this_day :
            # THE LETTER
            letter = open(f"./letter_templates/letter_{random.randint(1, 3)}.txt")
            content = letter.read()
            the_final_letter = content.replace("[NAME]" , row[0] )

            # Send the letter

            with  smtplib.SMTP("smtp.gmail.com", 587) as  connection :
                connection.starttls()
                connection.login(MY_EMAIL ,MY_PASSWORD)
                connection.sendmail(from_addr=MY_EMAIL,
                                    to_addrs="receiver@gmail.com",
                                    msg=f"Subject:Happy Birthday!\n\n{the_final_letter}" )


