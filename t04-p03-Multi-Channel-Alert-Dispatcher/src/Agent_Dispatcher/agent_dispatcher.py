
def notify(channel,message,*recipients,priority,**metadata):

    records = []

    for recipient in recipients:
        record = {
            'channel' : channel,
            'to' : recipient,
            'msg' : message,
            'priority' : priority
        }

        for key, value in metadata.items():
            record[key] = value

        records.append(record)

    return records

result = notify(
    'sms',
    'This is a test message',
    'op1',
    'op2',
    priority='high',
    region='south'
)

print(result)

 