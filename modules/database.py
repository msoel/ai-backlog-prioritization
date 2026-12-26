import sqlite3

DATABASE_NAME = "data/backlog.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    # Backlog items table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS backlog_items (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT,
            type TEXT
        )
    """)

    # RICE estimates table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rice_estimates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            backlog_item_id INTEGER NOT NULL UNIQUE,
            reach REAL NOT NULL,
            impact REAL NOT NULL,
            confidence REAL NOT NULL,
            effort REAL NOT NULL,
            rice_score REAL NOT NULL,
            FOREIGN KEY (backlog_item_id)
                REFERENCES backlog_items(id)
                ON DELETE CASCADE
        )
    """)
    # WSJF estimates table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS wsjf_estimates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            backlog_item_id INTEGER NOT NULL UNIQUE,
            user_business_value REAL NOT NULL,
            time_criticality REAL NOT NULL,
            risk_reduction REAL NOT NULL,
            job_size REAL NOT NULL,
            wsjf_score REAL NOT NULL,
            FOREIGN KEY (backlog_item_id)
                REFERENCES backlog_items(id)
                ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()


def save_rice_estimate(
    backlog_item_id,
    reach,
    impact,
    confidence,
    effort,
    rice_score
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO rice_estimates (
            backlog_item_id,
            reach,
            impact,
            confidence,
            effort,
            rice_score
        )
        VALUES (?, ?, ?, ?, ?, ?)

        ON CONFLICT(backlog_item_id)
        DO UPDATE SET
            reach = excluded.reach,
            impact = excluded.impact,
            confidence = excluded.confidence,
            effort = excluded.effort,
            rice_score = excluded.rice_score
    """, (
        backlog_item_id,
        reach,
        impact,
        confidence,
        effort,
        rice_score
    ))

    conn.commit()
    conn.close()


def get_all_rice_estimates():

    conn = get_connection()

    query = """
        SELECT
            b.id,
            b.title,
            r.reach,
            r.impact,
            r.confidence,
            r.effort,
            r.rice_score

        FROM rice_estimates r

        JOIN backlog_items b
            ON r.backlog_item_id = b.id

        ORDER BY r.rice_score DESC
    """

    cursor = conn.cursor()
    cursor.execute(query)

    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]

    conn.close()

    import pandas as pd

    return pd.DataFrame(rows, columns=columns)

def sync_backlog_items(backlog):

    conn = get_connection()
    cursor = conn.cursor()

    for _, item in backlog.iterrows():

        cursor.execute("""
            INSERT INTO backlog_items (
                id, title, description, type
            )
            VALUES (?, ?, ?, ?)

            ON CONFLICT(id)
            DO UPDATE SET
                title = excluded.title,
                description = excluded.description,
                type = excluded.type
        """, (
            int(item["id"]),
            item["title"],
            item["description"],
            item["type"]
        ))

    conn.commit()
    conn.close()

def save_wsjf_estimate(
    backlog_item_id,
    user_business_value,
    time_criticality,
    risk_reduction,
    job_size,
    wsjf_score
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO wsjf_estimates (
            backlog_item_id,
            user_business_value,
            time_criticality,
            risk_reduction,
            job_size,
            wsjf_score
        )
        VALUES (?, ?, ?, ?, ?, ?)

        ON CONFLICT(backlog_item_id)
        DO UPDATE SET
            user_business_value = excluded.user_business_value,
            time_criticality = excluded.time_criticality,
            risk_reduction = excluded.risk_reduction,
            job_size = excluded.job_size,
            wsjf_score = excluded.wsjf_score
    """, (
        backlog_item_id,
        user_business_value,
        time_criticality,
        risk_reduction,
        job_size,
        wsjf_score
    ))

    conn.commit()
    conn.close()

    def get_all_wsjf_estimates():

        conn = get_connection()

        query = """
            SELECT
                b.id,
                b.title,
                w.user_business_value,
                w.time_criticality,
                w.risk_reduction,
                w.job_size,
                w.wsjf_score

            FROM wsjf_estimates w

            JOIN backlog_items b
                ON w.backlog_item_id = b.id

            ORDER BY w.wsjf_score DESC
        """

        import pandas as pd

        df = pd.read_sql_query(query, conn)

        conn.close()

        return df

def get_all_wsjf_estimates():

    conn = get_connection()

    query = """
        SELECT
            b.id,
            b.title,
            w.user_business_value,
            w.time_criticality,
            w.risk_reduction,
            w.job_size,
            w.wsjf_score

        FROM wsjf_estimates w

        JOIN backlog_items b
            ON w.backlog_item_id = b.id

        ORDER BY w.wsjf_score DESC
    """

    import pandas as pd

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df