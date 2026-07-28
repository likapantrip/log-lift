from fastapi import APIRouter
import app.schemas.goal as goal_schemas

router = APIRouter(
    prefix="/goals",
    tags=["Goals"],
)


# 目標一覧を取得する
@router.get("", response_model=list[goal_schemas.GoalResponse])
def get_goals():
    pass


# 目標詳細を取得する
@router.get("/{goal_id}", response_model=goal_schemas.GoalResponse)
def get_goal(goal_id: int):
    pass


# 目標を登録する
@router.post("", response_model=goal_schemas.GoalResponse, status_code=201)
def create_goal(goal: goal_schemas.GoalCreate):
    pass


# 目標を更新する
@router.patch("/{goal_id}", response_model=goal_schemas.GoalResponse)
def update_goal(
    goal_id: int,
    goal: goal_schemas.GoalUpdate,
):
    pass


# 目標を削除する
@router.delete("/{goal_id}", status_code=204)
def delete_goal(goal_id: int):
    pass
