## アプリ名
LogLift（ログリフト）

## アプリ概要
目標設定を行い、日々の学習ログを蓄積。AIがデータ分析し、Keepを重視したKPT法(KeepとTryのみを表示し、Problemは表示しない)で目標ごとに週次レポートを作成する。

## 環境構築
### 前提条件
- Python 3.13以上
- Node.js 20以上
- PostgreSQL 14以上

### バックエンド
1. 下記コードを順に実行する
	```bash
	cd backend
	python3 -m venv venv
	source venv/bin/activate
	pip install -r requirements.txt
	cp .env.example .env
	```
1. `.env` ファイルを編集し、DB接続情報を設定する

### DB作成
1. PostgreSQLを開く
	```bash
	psql
	```
1. 必要に応じてadminユーザーを作成する
	```sql
	CREATE USER admin WITH PASSWORD 'your_password';
	```
1. loglift_dbを追加する
	```sql
	CREATE DATABASE loglift_db OWNER admin;
	```
1. PostgreSQLを閉じる
	```sql
	\q
	```
1. マイグレーションを実行する
	```bash
	cd backend
	source venv/bin/activate
	alembic upgrade head
	```

### フロントエンド
1. 下記コードを順に実行する
	```bash
	cd frontend
	npm install
	```

## アプリ起動方法
1. バックエンドを起動する
	```bash
	cd backend
	source venv/bin/activate
	uvicorn app.main:app --reload --port 8000
	```
1. フロントエンドを起動する
	```bash
	cd frontend
	npm run dev
	```
1. ブラウザにアクセスする
	- Frontend: http://localhost:3000
	- Swagger: http://localhost:8000/docs

## 技術スタック
- Frontend：Next.js
- Backend：FastAPI
- Database：PostgreSQL
- ORM：SQLAlchemy
- Migration：Alembic

## フォルダ構成
```
log-lift/
├─ backend/
│   ├─ .env
│   ├─ .env.example
│   ├─ alembic/
│   │   ├─ env.py
│   │   ├─ README
│   │   ├─ script.py.mako
│   │   └─ versions/
│   ├─ alembic.ini
│   ├─ app/
│   │   ├─ api/
│   │   │   ├─ goals.py
│   │   │   └─ learning_logs.py
│   │   ├─ db.py
│   │   ├─ enums/
│   │   │   └─ goal_status.py
│   │   ├─ main.py
│   │   ├─ models/
│   │   │   ├─ goal.py
│   │   │   └─ learning_log.py
│   │   ├─ schemas/
│   │   │   ├─ goal.py
│   │   │   └─ learning_log.py
│   │   └─ __init__.py
│   └─ requirements.txt
├─ frontend/
│   ├─ .env.local
│   ├─ .gitignore
│   ├─ eslint.config.mjs
│   ├─ next-env.d.ts
│   ├─ next.config.ts
│   ├─ app/
│   │   ├─ favicon.ico
│   │   ├─ globals.css
│   │   ├─ goals/
│   │   │   └─ [id]/
│   │   │       └─ page.tsx
│   │   ├─ layout.tsx
│   │   └─ page.tsx
│   ├─ components/
│   │   ├─ DateCard.tsx
│   │   ├─ Footer.tsx
│   │   ├─ Header.tsx
│   │   ├─ MessageCard.tsx
│   │   └─ StatisticsCard.tsx
│   ├─ features/
│   │   ├─ goal/
│   │   └─ learning-log/
│   ├─ public/
│   └─ styles/
└─ README.md
```

## ペルソナ
学んでいるが、成長を実感できずに不安になる人

## 機能
- 目標設定のCRUD機能
	- 目標名
	- 説明
	- 目標値（週○分）
	- 開始日
	- 終了日
	- ステータス
- 学習ログのCRUD機能
	- 目標ID
	- 学習日
	- 学習時間(分)
	- 学習結果
	- 感想
- 週次レポート作成(ロジック)
	- 目標ID
	- レポート発行日
	- 集計開始日
	- 集計終了日
	- 累計学習時間
	- 目標値
	- 週次目標達成率(先週の学習時間/目標値)
- 週次レポート作成(AI)
	- 総評
	- Keep(良かった点)
	- Try(挑戦)

### 初期段階で実装しない機能
週次レポート作成(AI)

## 画面遷移図
```mermaid
graph LR
  %% 画面遷移図
  A[ダッシュボード画面] --> B[目標詳細画面]
  B --> A

  %% 補足説明
	C[[表示内容: 今週の今日までの達成率、今週の今日までの総学習時間、今週の今日までの目標学習時間、目標一覧]] --> A
	D[[モーダルウィンドウ: 目標作成]] --> A
  E[[表示内容: 先週の週次レポート、累計時間、ログ一覧]] --> B
  F[[モーダルウィンドウ: 目標編集、ステータス変更]] --> B
  G[[モーダルウィンドウ: ログ作成・編集・削除]] --> B
```

## 画面一覧
|画面名|表示内容|
|-|-|
|ダッシュボード画面|上段: 今週の今日までの達成率 + 今週の今日までの総学習時間(分) + 今週の今日までの目標学習時間(分)<br>下段: 目標一覧|
|目標詳細画面|上段: 先週のレポート + 累計時間 ※右上に目標アーカイブボタン<br>下段: ログ作成ボタン、ログ一覧(ログ削除ボタン)|

## ディレクトリ
### 全体構成
```
log-lift/
├── frontend/ # フロントエンド（UI・画面管理）
└── backend/  # バックエンド（API・ビジネスロジック）
```

### Frontend
```
frontend/
├── app/        # 画面（Next.js App Router / ページ・レイアウト）
├── components/ # 再利用可能なUIコンポーネント（ボタン・カードなど）
├── features/   # 機能単位のモジュール（goal, learning-logなど）
└── styles/     # グローバルスタイル・テーマ
```

### Backend

## テーブル設計
### goalsテーブル
目標情報を管理するテーブル

|Column|Type|Nullable|Default|Description|
|-|-|-|-|-|
|id|bigint|No|GENERATED ALWAYS AS IDENTITY||
|name|varchar(100)|No||目標名|
|description|text|Yes||説明|
|weekly_target_minutes|integer|No||目標値(週○分)|
|start_date|date|No||開始日|
|end_date|date|No||終了日|
|status|integer|No|0|0: アクティブ<br>1: クローズ<br>2: アーカイブ|
|created_at|timestamptz|No|CURRENT_TIMESTAMP|作成日時|
|updated_at|timestamptz|No|CURRENT_TIMESTAMP|更新日時|

#### INDEX / CONSTRAINT
PRIMARY KEY (id)
CONSTRAINT chk_goals_date
CHECK (end_date >= start_date)
CONSTRAINT chk_weekly_target_positive
CHECK (weekly_target_minutes > 0)
CONSTRAINT chk_goals_status
CHECK (status IN (0,1,2))

#### 仕様
- 更新日時はDBトリガーで自動更新
- アーカイブ削除なので、物理削除は行わない
- アーカイブ削除は手動で行う
- 終了日の翌月曜日に週次レポート作成後、ステータスを「クローズ」に自動更新する
- 同名タイトルは許可
- 下記制御は、アプリケーション層で行う
	- ステータスがクローズ or アーカイブの場合、学習ログ登録および更新不可

### learning_logsテーブル
学習ログを管理するテーブル

|Column|Type|Nullable|Default|Description|
|-|-|-|-|-|
|id|bigint|No|GENERATED ALWAYS AS IDENTITY||
|goal_id|bigint|No|||
|study_date|date|No||学習日|
|study_minutes|integer|No||学習時間(分)|
|result|text|Yes||学習結果|
|reflection|text|Yes||感想|
|created_at|timestamptz|No|CURRENT_TIMESTAMP|作成日時|
|updated_at|timestamptz|No|CURRENT_TIMESTAMP|更新日時|

#### INDEX / CONSTRAINT
PRIMARY KEY (id)
INDEX (goal_id, study_date)
FOREIGN KEY (goal_id)
REFERENCES goals(id)
ON DELETE RESTRICT
CONSTRAINT chk_study_minutes_positive
CHECK (study_minutes > 0)

#### 仕様
- 更新日時はDBトリガーで自動更新
- 下記制御は、アプリケーション層で行う
	- 目標の開始日よりも過去日のログ登録は不可
	- 目標の終了日よりも未来日のログ登録は不可

### weekly_reportsテーブル
週次レポートを管理するテーブル

|Column|Type|Nullable|Default|Description|
|-|-|-|-|-|
|id|bigint|No|GENERATED ALWAYS AS IDENTITY||
|goal_id|bigint|No|||
|issue_date|date|No||レポート発行日|
|period_start_date|date|No||集計開始日|
|period_end_date|date|No||集計終了日|
|weekly_study_minutes|integer|No||累計学習時間|
|target_minutes|integer|No||目標値|
|achievement_rate|numeric(5,1)|No||週次目標達成率（%）|
|ai_summary|text|Yes||総評|
|ai_keep|text|Yes||Keep（良かった点）|
|ai_try|text|Yes||Try（挑戦）|
|created_at|timestamptz|No|CURRENT_TIMESTAMP|作成日時|
|updated_at|timestamptz|No|CURRENT_TIMESTAMP|更新日時|

#### INDEX / CONSTRAINT
PRIMARY KEY (id)
UNIQUE (goal_id, period_start_date)
FOREIGN KEY (goal_id)
REFERENCES goals(id)
ON DELETE RESTRICT
CHECK (achievement_rate >= 0)

#### 仕様
- 週次レポートはスナップショットとして扱う
- レポート作成時点の目標値を保存する
- 週次達成率は小数点第一位を四捨五入する
- 週次達成率は0以上とする
- 更新日時はDBトリガーで自動更新
- 下記制御は、アプリケーション層で行う
	- 週次レポートの作成は、毎週月曜日に行う
	- 週次レポートの再発行は行わない
	- 週次レポート作成日（月曜日）を発行日とする
	- 集計開始日は発行日の7日前とする
	- 集計終了日は発行日の1日前とする
	- レポート作成対象は「アクティブ」かつ「終了日を含む週」までとする
	- 目標終了日よりも週開始日が未来日の場合、週次レポートを作成しない
		- 目標終了日が月曜日以外の場合、月曜日から目標終了日のレポートを作成する
		- 目標終了日が月曜日以外の場合、週次目標達成率は日割り計算する
		- 集計終了日は目標終了日を超えない
	- 目標のステータスがクローズの場合、週次レポートを作成しない
