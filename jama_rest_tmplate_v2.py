import requests
import sys
from requests.auth import HTTPBasicAuth
import json


###  使用するURLに合わせ変更してください
BASIC_URL = "https://accelsoft-2023.jamacloud.com"


### ベーシック認証のユーザー名とパスワードを設定
username1 = 'xxxxxxxxxxxxxxxx'
password1 = 'xxxxxxxxxxxxxxxx'

### OAuTH使用時は生成したクライアントID、シークレットを設定してください
client_id = 'xxxxxxxxxxxxxxxx'
client_secret = 'xxxxxxxxxxxxxxxx'


class JamaRest(  ):

    def __init__(self, auth_mode,url,user=None,passwd=None,clientID=None,clientSecret=None):

        self.auth_mode=auth_mode
        self.base_url = url
        self.user = user
        self.passwd = passwd
        self.clientID = clientID
        self.clientSecret=clientSecret
        self.session = requests.Session()
        self.verify = None
        self.proxies = None
        self.access_token = None
        self.headers = None

    def authenticate( self ):
    
        if self.auth_mode == 'OAUTH':
            return self.oauth_authenticate()
        self.session.auth = HTTPBasicAuth( username1, password1 )
        return True
        
    def oauth_authenticate( self ):
        oauth_url = self.base_url + "/rest/oauth/token"
        ret = self.session.post(oauth_url, \
            auth=HTTPBasicAuth(self.clientID, self.clientSecret),\
            data={"grant_type": "client_credentials"})
            
        self.access_token = json.loads(ret.text)['access_token']
        self.headers =  {"Authorization": "Bearer {}".format(self.access_token)}
        return True

    def get_request( self, req_url ):
        print(req_url)
        ret = self.session.get(req_url, headers=self.headers)
        #print(ret.status_code)
        return json.loads(ret.text)

    def del_request( self, req_url ):
        print(req_url)
        #ret = self.session.get(req_url, headers=self.headers)
        ret = self.session.delete(req_url, headers=self.headers)
        print(ret.status_code)
        return json.loads(ret.text)

    def get_projects( self ):
        get_url = self.base_url + "/rest/latest/projects"
        return self.get_request(get_url)

    def get_project( self, proj_ID ):
        get_url = self.base_url + "/rest/latest/projects/"  + str(proj_ID)
        return self.get_request(get_url)

    def get_itemtypes( self, proj_ID ):
        get_url = self.base_url + "/rest/latest/projects/" + str(proj_ID) + "/itemtypes"
        return self.get_request(get_url)

    def get_items_by_type( self, proj_ID, item_type ):
        get_url = self.base_url + "/rest/latest/abstractitems?project=" + str(proj_ID) + "&itemType=" + str(item_type)
        return self.get_request(get_url)

    def get_releases_by_proj( self, proj_ID ):
        get_url = self.base_url + "/rest/latest/releases?project=" + str(proj_ID)
        return self.get_request(get_url)

    def get_release_of_proj( self, proj_ID, release ):
        get_url = self.base_url + "/rest/latest/abstractitems?project=" + str(proj_ID) + "&release=" + str(release)
        return self.get_request(get_url)


if __name__ == '__main__':

    ## BASICモードの時はこちらを使う
    #jama_rest = JamaRest(auth_mode='BASIC', \
    #    url=BASIC_URL,\
    #    user=username1, \
    #    passwd=password1)

    jama_rest = JamaRest(auth_mode='OAUTH', \
        url=BASIC_URL,\
        clientID=client_id, \
        clientSecret=client_secret)
    
    jama_rest.authenticate()
    ret_json = jama_rest.get_projects()
    #print(json.dumps(ret_json, indent=4, sort_keys=True, separators=(',', ': ')))

    print ("プロジェクト一覧リスト :")
    for curr_data in ret_json["data"]:
        name = curr_data["fields"]["name"]
        print(name)
	
    print ("\nNext プロジェクトID指定 入力(65):")
    projectID = input()
    if(len(projectID) == 0):
        projectID = 65
        
    ret_json = jama_rest.get_project(projectID)
    name = ret_json["data"]["fields"]["name"]
    print("指定プロジェクト名:" + name)

    print ("\n 指定のプロジェクトのアイテムタイプを調べます<<Hit Return>>")
    input()
    ret_json = jama_rest.get_itemtypes(projectID)
    #print(json.dumps(ret_json, indent=4, sort_keys=True, separators=(',', ': ')))

    for curr_data in ret_json["data"]:
        name = curr_data["typeKey"]
        outstr = name
        if(len(name) > 0):
            outstr = outstr + " : " + str(curr_data["id"])
            print(outstr)


    print ("\n 指定アイテムタイプのアイテム取得")
    print ("\n アイテムタイプを入力(33)((TXT))")
    itemtype = input()
    if(len(itemtype) == 0):
        itemtype = 33
    ret_json = jama_rest.get_items_by_type(projectID,itemtype)
    print(json.dumps(ret_json, indent=4, sort_keys=True, separators=(',', ': ')))
    #print(json.dumps(ret_json["data"], indent=4, sort_keys=True, separators=(',', ': ')))


    print ("\n 指定のプロジェクトのリリース一覧取得<<Hit Return>>")
    ret_json = jama_rest.get_releases_by_proj(projectID)
    for curr_data in ret_json["data"]:
        name = curr_data["name"]
        outstr = name
        if(len(name) > 0):
            outstr = outstr + " : " + str(curr_data["id"])
            print(outstr)
	
    print ("\n 指定のプロジェクトのリリース詳細取得")
    print ("\n リリースIDを入力(85)")
    release = input()
    if(len(release) == 0):
        release = 85
    ret_json = jama_rest.get_release_of_proj(projectID,release)
    print(json.dumps(ret_json, indent=4, sort_keys=True, separators=(',', ': ')))
