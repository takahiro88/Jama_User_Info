# List all registerd Jama users
# 2022.09.28 initial create T.Tala

from py_jama_rest_client.client import JamaClient
import os
import csv


if os.environ.get('LOGIN_OAUTH') == 'True':
    g_LOGIN_OAUTH = True
else:
    g_LOGIN_OAUTH = False
    
class CSVWriter:
    def __init__(self, filename):
        self.filename = filename
        self.data = []

    def add_row(self, row_data):
        self.data.append(row_data)

    def save(self):
        with open(self.filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerows(self.data)

def main():

    JAMA_URL = os.environ.get('JAMA_URL')
    if g_LOGIN_OAUTH == True:
        # 認証情報は環境変数にある前提
        CREDENTIALS        = (os.environ.get('JAMA_CLIENT_ID'), os.environ.get('JAMA_CLIENT_SECRET')) 
        jama_client = JamaClient(JAMA_URL, credentials=CREDENTIALS, oauth=True)
    else:
        # 認証情報は環境変数にある前提
        import urllib3
        from urllib3.exceptions import InsecureRequestWarning
        urllib3.disable_warnings(InsecureRequestWarning)
        
        CREDENTIALS        = (os.environ.get('JAMA_USERNAME'), os.environ.get('JAMA_PASSWORD'))
        jama_client = JamaClient(JAMA_URL, credentials=CREDENTIALS, verify=False)




    userInfo = jama_client.get_users()

    csv_writer = CSVWriter('Jamausers.csv')

    for userProf in userInfo:
        csv_writer.add_row([
            userProf['username'],
            userProf['firstName'],
            userProf['lastName'],
            userProf['email'],
            'PassWord123',
            '',
            '',
            '',
            'C',
            'Add',
            'Company'
        ])

    csv_writer.save()



if __name__ == '__main__':
    main()