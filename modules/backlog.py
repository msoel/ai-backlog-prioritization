import pandas as pd


REQUIRED_COLUMNS = [
    "id",
    "title",
    "description",
    "type"
]


def load_backlog(file_path):
    """Load backlog items from a CSV file."""
    return pd.read_csv(file_path)


def add_backlog_item(
    backlog,
    title,
    description,
    item_type
):
    """Add a new backlog item."""

    new_id = (
        int(backlog["id"].max()) + 1
        if not backlog.empty
        else 1
    )

    new_item = {
        "id": new_id,
        "title": title,
        "description": description,
        "type": item_type
    }

    return pd.concat(
        [backlog, pd.DataFrame([new_item])],
        ignore_index=True
    )


def delete_backlog_item(backlog, item_id):
    """Delete an item using its ID."""

    return backlog[
        backlog["id"] != item_id
    ].reset_index(drop=True)
