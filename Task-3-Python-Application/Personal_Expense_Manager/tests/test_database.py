import pytest 
from database import (
    add_expense,
    delete_expense,
    get_category_summary,
    get_expenses,
    get_monthly_summary,
    get_total_expenses,
)

def test_add_and_list_expense(tmp_path):
    db_file = tmp_path / "test.db"
    expense_id = add_expenses(
        "Lunch", 120, "Food", "2026-12-17", db_file
    )
    records = get_expenses(db_file)

    assert expense_id == 1
    assert len(records) == 1
    assert records[0]["title"] == "Lunch"
    assert records[0]["amount"] == 120

    def test_reject_invalid_amount(tmp_path):
        db_file = tmp_path / "test.db"

        with pytest.raises(ValueError):
            add_expense(
                "Lunch", -10, "Food", "2026-12-18", db_file
            )

            def test_reject_invalid_date(tmp_path):
                db_file = tmp_path / "test.db"

                with pytest.raises(ValueError):
                    add_expense(
                        "Lunch", 100, "Food", "18-12-2026", db_file
                    )

                    def test_summary_and_delete(tmp_path):
                        db_file = tmp_path / "test.db"

                        add_expense(
                            "Lunch", 100, "Food", "2026-12-18", db_file
                        )
                        add_expense(
                            "Bus", 30, "Travel", "2026-12-18", db_file
                        )

                        assert get_total_expense(db_file) == 130

                        assert get_monthly_summary(
                            2026, 12, db_file
                        ) == 130

                        assert get_category_summary(db_file) == [
                            ("Food", 100.0),
                            ("Travel", 30.0)
                        ]

                        assert delete_expense(1, db_file) is True
                        assert delete_expense(1, db_file) is False
                        assert get_total_expense(db_file) == 30