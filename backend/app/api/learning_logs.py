from fastapi import APIRouter
import app.schemas.learning_log as learning_log_schemas

router = APIRouter(
    prefix="/learning-logs",
    tags=["Learning Logs"],
)


# 学習ログ一覧を取得する
@router.get("", response_model=list[learning_log_schemas.LearningLogResponse])
def get_learning_logs():
    pass


# 学習ログ詳細を取得する
@router.get(
    "/{learning_log_id}",
    response_model=learning_log_schemas.LearningLogResponse,
)
def get_learning_log(learning_log_id: int):
    pass


# 学習ログを登録する
@router.post(
    "",
    response_model=learning_log_schemas.LearningLogResponse,
    status_code=201,
)
def create_learning_log(
    learning_log: learning_log_schemas.LearningLogCreate,
):
    pass


# 学習ログを更新する
@router.patch(
    "/{learning_log_id}",
    response_model=learning_log_schemas.LearningLogResponse,
)
def update_learning_log(
    learning_log_id: int,
    learning_log: learning_log_schemas.LearningLogUpdate,
):
    pass


# 学習ログを削除する
@router.delete("/{learning_log_id}", status_code=204)
def delete_learning_log(learning_log_id: int):
    pass
