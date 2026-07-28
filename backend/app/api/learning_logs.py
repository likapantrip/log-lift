from fastapi import APIRouter

router = APIRouter(
    prefix="/learning-logs",
    tags=["Learning Logs"],
)


# 学習ログ一覧を取得する
@router.get("")
def get_learning_logs():
    pass


# 学習ログ詳細を取得する
@router.get("/{learning_log_id}")
def get_learning_log(learning_log_id: int):
    pass


# 学習ログを登録する
@router.post("")
def create_learning_log():
    pass


# 学習ログを更新する
@router.patch("/{learning_log_id}")
def update_learning_log(learning_log_id: int):
    pass


# 学習ログを削除する
@router.delete("/{learning_log_id}")
def delete_learning_log(learning_log_id: int):
    pass
