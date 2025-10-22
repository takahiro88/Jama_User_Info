# Jama User Info

Jama Connect のユーザー情報を取得・出力するためのPythonスクリプト集です。

## 概要

このプロジェクトは、Jama Connect APIを使用してユーザー情報を取得し、CSV形式で出力するツールを提供します。

## ファイル構成

- `Jama_Export_Users.py` - 全登録ユーザーをCSV形式で出力(Import可能形式)
- `Jama_Get_Users.py` - ユーザー情報取得
- `Jama_Get_Usergroups.py` - ユーザーグループ情報取得
- `Jama_Get_UsersOfgroups.py` - グループ別ユーザー情報取得
- `py_jama_rest_client/` - Jama REST APIクライアントライブラリ

## 主要機能

### Jama_Export_Users.py
- Jama Connectの全登録ユーザー情報を取得
- CSV形式でユーザーデータを出力（`Jamausers.csv`）
- OAuth認証とベーシック認証の両方に対応

## 必要な環境

- Python 3.6以上
- 必要なライブラリ：
  - py_jama_rest_client（付属）
  - urllib3
  - csv（標準ライブラリ）

## セットアップ

### 1. 環境変数の設定

以下の環境変数を設定してください：

#### OAuth認証を使用する場合
```bash
export LOGIN_OAUTH=True
export JAMA_URL=https://your-jama-instance.jamacloud.com
export JAMA_CLIENT_ID=your_client_id
export JAMA_CLIENT_SECRET=your_client_secret
```

#### ベーシック認証を使用する場合
```bash
export LOGIN_OAUTH=False
export JAMA_URL=https://your-jama-instance.jamacloud.com
export JAMA_USERNAME=your_username
export JAMA_PASSWORD=your_password
```

## 使用方法

### ユーザー情報のCSV出力

```bash
python Jama_Export_Users.py
```

実行すると、`Jamausers.csv`ファイルが生成されます。

### CSV出力形式

各行には以下の情報が含まれます：

| 列番号 | 内容 | 説明 |
|--------|------|------|
| 1 | username | ユーザー名 |
| 2 | firstName | 名前 |
| 3 | lastName | 姓 |
| 4 | email | メールアドレス |
| 5 | password | 固定値（"PassWord123"） |
| 6-8 | (空白) | 空のフィールド |
| 9 | C | 固定値 |
| 10 | Add | 固定値 |
| 11 | Company | 固定値 |

## セキュリティ注意事項

- 認証情報は環境変数として設定し、コードに直接記述しないでください
- OAuth認証の使用を推奨します
- 生成されたCSVファイルには機密情報が含まれる可能性があるため、適切に管理してください

## トラブルシューティング

### SSL証明書エラーが発生する場合
ベーシック認証使用時、SSL証明書の検証を無効にしています。本番環境では適切な証明書を使用してください。

### 環境変数が認識されない場合
- 環境変数が正しく設定されているか確認してください
- スクリプト実行前にシェルを再起動してみてください

## ライセンス

このプロジェクトは社内利用を目的としています。

## 更新履歴

- 2022.09.28 - 初期作成（T.Tala）
- 2025.10.23 - Excel出力からCSV出力に変更、データ形式の調整

## 作者

T.Tala