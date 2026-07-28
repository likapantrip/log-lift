from fastapi import APIRouter

router = APIRouter(
    prefix="/goals",
    tags=["Goals"],
)


# 目標一覧を取得する
@router.get("")
def get_goals():
    pass


# 目標詳細を取得する
@router.get("/{goal_id}")
def get_goal(goal_id: int):
    pass


# 目標を登録する
@router.post("")
def create_goal():
    pass


# 目標を更新する
@router.patch("/{goal_id}")
def update_goal(goal_id: int):
    pass


# 目標を削除する
@router.delete("/{goal_id}")
def delete_goal(goal_id: int):
    pass
