# List all registerd Jama users
# 2022.09.28 initial create T.Tala

from py_jama_rest_client.client import JamaClient
import os
import openpyxl


if os.environ.get('LOGIN_OAUTH') == 'True':
    g_LOGIN_OAUTH = True
else:
    g_LOGIN_OAUTH = False
    
class ExcelSheet:
    def __init__(self):
        self.__wb = openpyxl.Workbook()
        self.__sheet = self.__wb.active
        self.__sheet.title = 'sheet_1'

        self.__top_row=1
        self.__top_col=0
        self.__w_col = self.__top_col
        self.__w_row = self.__top_row

    # 数字の0~ をエクセルの A~ に変換
    def numToAB(self,w_col):
        w1 = int(w_col/26)
        w2 = w_col%26+1
        num2alpha = lambda c: chr(c+64)
        str = num2alpha(w2)
        if(w1>0):
            str = num2alpha(w1) + str
        return str

    def putStr(self,wrt_srt, w_col, w_row):
        w_cell =self.numToAB(w_col) + str(w_row)
        self.__sheet[w_cell] = wrt_srt

    def close(self,filename):
        self.__wb.save(filename)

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

    excel_sheet = ExcelSheet()
    excel_sheet.putStr('ID',0,1)
    excel_sheet.putStr('Username',1,1)
    excel_sheet.putStr('Firstname',2,1)
    excel_sheet.putStr('Lastname',3,1)
    excel_sheet.putStr('Email',4,1)
    excel_sheet.putStr('Active',5,1)

    row = 2
    for userProf in userInfo:
        excel_sheet.putStr(str(userProf['id']),0,row)
        excel_sheet.putStr(userProf['username'],1,row)
        excel_sheet.putStr(userProf['firstName'],2,row)
        excel_sheet.putStr(userProf['lastName'],3,row)
        excel_sheet.putStr(userProf['email'],4,row)
        if userProf['active'] == True:
            Active = 'True'
        else:
            Active = 'False'
        excel_sheet.putStr(Active,5,row)
        row = row+1

    excel_sheet.close('Jamausers.xlsx')



if __name__ == '__main__':
    main()