# List Jama users of specified groups
# 2022.09.28 initial create T.Tala
from py_jama_rest_client.client import JamaClient
import os
import openpyxl
from datetime import datetime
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
    
    GROUP_ID_LIST     =  [25,32, 33,75 ]

    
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

    excel_sheet = ExcelSheet()
    #excel_sheet.putStr('Group',0,1)
    #excel_sheet.putStr('ID',1,1)
    #excel_sheet.putStr('name',1,1)
    #excel_sheet.putStr('username',2,1)
    #excel_sheet.putStr('email',3,1)
    jama_users = jama_client.get_users()
    lst_Group = jama_client.get_usergroups()

    excel_row = 1
    for Ginfo in lst_Group:
        excel_col = 0
        userInfo = jama_client.get_usergroups(groupNo=Ginfo['id'],getUsers=True,allowed_results_per_page=50)

        excel_sheet.putStr(Ginfo['name'],excel_col,excel_row)
        excel_sheet.putStr('License Type',excel_col+1,excel_row)
        #excel_sheet.putStr(GROUP_NAME[excel_col],excel_col,excel_row)
        excel_row = excel_row+1

        for userProf in userInfo:
            #excel_sheet.putStr(userProf['name'],excel_col,excel_row)
            #excel_sheet.putStr(userProf['username'],excel_col,excel_row)
            excel_sheet.putStr(userProf['email'],excel_col,excel_row)
            theUserData = list(filter(lambda item:item['id']== userProf['id'], jama_users))[0]
            excel_sheet.putStr(theUserData['licenseType'],excel_col+1,excel_row)
            excel_row = excel_row+1
        excel_row = excel_row+1

    now = datetime.now()
    print(now)
    fname = "jamaUserOfGroups%04d%02d%02d%02d.xlsx" % (now.year,now.month, now.day, now.hour)

    excel_sheet.close(fname)



if __name__ == '__main__':
    main()