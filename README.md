# jama_simple_template
Jama REST APIの簡単なテスト

##  使用時には以下を変更してください


###  使用するURLに合わせ変更してください
BASIC_URL = "https://accelsoft-2023.jamacloud.com"


### ベーシック認証のユーザー名とパスワードを設定
username1 = 'xxxxxxxxxxxxxxxx'
password1 = 'xxxxxxxxxxxxxxxx'

### OAuTH使用時は生成したクライアントID、シークレットを設定してください
client_id = 'xxxxxxxxxxxxxxxx'
client_secret = 'xxxxxxxxxxxxxxxx'

main()の初期化処理を Basic認証、OAUTH認証によって使用コードを切り替えてください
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
