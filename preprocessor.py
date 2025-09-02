import re
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def preprocess(data):
    # WhatsApp chat format: "dd/mm/yy, hh:mm AM/PM - user: message"
    pattern = r'(\d{1,2}/\d{1,2}/\d{2,4}, \s?\d{1,2}:\d{2}\s?[APap][Mm]) - (.+)'

    messages = re.findall(pattern, data)

    dates = []
    users = []
    user_messages = []

    for match in messages:
        date = match[0]
        message = match[1]

        # split user & message
        if ": " in message:
            user, msg = message.split(": ", 1)
        else:
            user = "group_notification"
            msg = message

        dates.append(date)
        users.append(user)
        user_messages.append(msg)

    df = pd.DataFrame({'date': dates, 'user': users, 'message': user_messages})

    # convert to datetime (support multiple formats)
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

    df['only_date'] = df['date'].dt.date
    df['year'] = df['date'].dt.year
    df['month_num'] = df['date'].dt.month
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['day_name'] = df['date'].dt.day_name()
    df['day_name'] = df['date'].dt.day_name()
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute

    period = []
    for hour in df[['day_name', 'hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))

    df['period'] = period

    return df
