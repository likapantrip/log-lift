"""add updated_at triggers

Revision ID: e5a533b05ce0
Revises: 06a894e0e656
Create Date: 2026-07-27 22:27:18.226374

"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'e5a533b05ce0'
down_revision: Union[str, Sequence[str], None] = '06a894e0e656'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 共通のトリガー関数を作成
    op.execute("""
    CREATE OR REPLACE FUNCTION set_updated_at()
    RETURNS TRIGGER AS $$
    BEGIN
        NEW.updated_at = NOW();
        RETURN NEW;
    END;
    $$ LANGUAGE plpgsql;
    """)

    # goalsテーブル
    op.execute("""
    CREATE TRIGGER trg_goals_updated_at
    BEFORE UPDATE ON goals
    FOR EACH ROW
    EXECUTE FUNCTION set_updated_at();
    """)

    # learning_logsテーブル
    op.execute("""
    CREATE TRIGGER trg_learning_logs_updated_at
    BEFORE UPDATE ON learning_logs
    FOR EACH ROW
    EXECUTE FUNCTION set_updated_at();
    """)


def downgrade() -> None:
    op.execute("""
    DROP TRIGGER IF EXISTS trg_goals_updated_at
    ON goals;
    """)

    op.execute("""
    DROP TRIGGER IF EXISTS trg_learning_logs_updated_at
    ON learning_logs;
    """)

    op.execute("""
    DROP FUNCTION IF EXISTS set_updated_at();
    """)
