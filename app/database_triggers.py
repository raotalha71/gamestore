from sqlalchemy import text

from app.core.database import engine

COLUMN_PATCHES = [
    ("tblProduct", "Description", "TEXT"),
    ("tblProduct", "BannerUrl", "TEXT"),
    ("tblProduct", "Platform", "TEXT"),
    ("tblProduct", "TokenPrice", "INTEGER"),
    ("tblProduct", "IsFeatured", "INTEGER NOT NULL DEFAULT 0"),
    ("tblProduct", "IsActive", "INTEGER NOT NULL DEFAULT 1"),
    ("tblProductLog", "Description", "TEXT"),
    ("tblProductLog", "BannerUrl", "TEXT"),
    ("tblProductLog", "Platform", "TEXT"),
    ("tblProductLog", "TokenPrice", "INTEGER"),
    ("tblProductLog", "IsFeatured", "INTEGER"),
    ("tblProductLog", "IsActive", "INTEGER"),
    ("tblProductLog", "OldDescription", "TEXT"),
    ("tblProductLog", "OldBannerUrl", "TEXT"),
    ("tblProductLog", "OldPlatform", "TEXT"),
    ("tblProductLog", "OldTokenPrice", "INTEGER"),
    ("tblProductLog", "OldIsFeatured", "INTEGER"),
    ("tblProductLog", "OldIsActive", "INTEGER"),
    ("tblProductBackup", "Description", "TEXT"),
    ("tblProductBackup", "BannerUrl", "TEXT"),
    ("tblProductBackup", "Platform", "TEXT"),
    ("tblProductBackup", "TokenPrice", "INTEGER"),
    ("tblProductBackup", "IsFeatured", "INTEGER NOT NULL DEFAULT 0"),
    ("tblProductBackup", "IsActive", "INTEGER NOT NULL DEFAULT 1"),
]


def ensure_columns(connection) -> None:
    for table, column, ddl in COLUMN_PATCHES:
        result = connection.execute(text(f"PRAGMA table_info({table})")).fetchall()
        column_names = {row[1] for row in result}
        if not column_names:
            # Table missing; creation will be handled by SQLAlchemy metadata sync.
            continue
        if column not in column_names:
            connection.execute(text(f"ALTER TABLE {table} ADD COLUMN {column} {ddl};"))


# SQL statements to create backup tables and triggers for automated logging and data replication
STATEMENTS = [
    """
    CREATE TABLE IF NOT EXISTS tblAdminBackup (
        AdminID TEXT PRIMARY KEY,
        Password TEXT NOT NULL,
        FullName TEXT NOT NULL,
        LastSynced TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        IsDeleted INTEGER NOT NULL DEFAULT 0
    );
    """,
    "DROP TRIGGER IF EXISTS trg_tblAdmin_after_insert;",
    "DROP TRIGGER IF EXISTS trg_tblAdmin_after_update;",
    "DROP TRIGGER IF EXISTS trg_tblAdmin_after_delete;",
    """
    CREATE TRIGGER trg_tblAdmin_after_insert
    AFTER INSERT ON tblAdmin
    FOR EACH ROW
    BEGIN
        INSERT INTO tblAdminLog (
            AdminID, Password, FullName,
            OldPassword, OldFullName,
            ActionType, ActionTime
        )
        VALUES (
            NEW.AdminID, NEW.Password, NEW.FullName,
            NULL, NULL,
            'INSERT', CURRENT_TIMESTAMP
        );

        INSERT INTO tblAdminBackup (AdminID, Password, FullName, LastSynced, IsDeleted)
        VALUES (NEW.AdminID, NEW.Password, NEW.FullName, CURRENT_TIMESTAMP, 0)
        ON CONFLICT(AdminID) DO UPDATE SET
            Password = excluded.Password,
            FullName = excluded.FullName,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblAdmin_after_update
    AFTER UPDATE ON tblAdmin
    FOR EACH ROW
    BEGIN
        INSERT INTO tblAdminLog (
            AdminID, Password, FullName,
            OldPassword, OldFullName,
            ActionType, ActionTime
        )
        VALUES (
            NEW.AdminID, NEW.Password, NEW.FullName,
            OLD.Password, OLD.FullName,
            'UPDATE', CURRENT_TIMESTAMP
        );

        INSERT INTO tblAdminBackup (AdminID, Password, FullName, LastSynced, IsDeleted)
        VALUES (NEW.AdminID, NEW.Password, NEW.FullName, CURRENT_TIMESTAMP, 0)
        ON CONFLICT(AdminID) DO UPDATE SET
            Password = excluded.Password,
            FullName = excluded.FullName,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblAdmin_after_delete
    AFTER DELETE ON tblAdmin
    FOR EACH ROW
    BEGIN
        INSERT INTO tblAdminLog (
            AdminID, Password, FullName,
            OldPassword, OldFullName,
            ActionType, ActionTime
        )
        VALUES (
            OLD.AdminID, OLD.Password, OLD.FullName,
            OLD.Password, OLD.FullName,
            'DELETE', CURRENT_TIMESTAMP
        );

        INSERT INTO tblAdminBackup (AdminID, Password, FullName, LastSynced, IsDeleted)
        VALUES (OLD.AdminID, OLD.Password, OLD.FullName, CURRENT_TIMESTAMP, 1)
        ON CONFLICT(AdminID) DO UPDATE SET
            Password = excluded.Password,
            FullName = excluded.FullName,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 1;
    END;
    """,
    """
    CREATE TABLE IF NOT EXISTS tblUserBackup (
        UserID INTEGER PRIMARY KEY,
        UserName TEXT NOT NULL,
        UserAge INTEGER NOT NULL,
        UserPhone TEXT NOT NULL,
        UserPass TEXT NOT NULL,
        LastSynced TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        IsDeleted INTEGER NOT NULL DEFAULT 0
    );
    """,
    "DROP TRIGGER IF EXISTS trg_tblUser_after_insert;",
    "DROP TRIGGER IF EXISTS trg_tblUser_after_update;",
    "DROP TRIGGER IF EXISTS trg_tblUser_after_delete;",
    """
    CREATE TRIGGER trg_tblUser_after_insert
    AFTER INSERT ON tblUser
    FOR EACH ROW
    BEGIN
        INSERT INTO tblUserLog (
            UserName, UserAge, UserPhone, UserPass,
            OldUserName, OldUserAge, OldUserPhone, OldUserPass,
            ActionType, ActionTime
        )
        VALUES (
            NEW.UserName, NEW.UserAge, NEW.UserPhone, NEW.UserPass,
            NULL, NULL, NULL, NULL,
            'INSERT', CURRENT_TIMESTAMP
        );

        INSERT INTO tblUserBackup (UserID, UserName, UserAge, UserPhone, UserPass, LastSynced, IsDeleted)
        VALUES (NEW.UserID, NEW.UserName, NEW.UserAge, NEW.UserPhone, NEW.UserPass, CURRENT_TIMESTAMP, 0)
        ON CONFLICT(UserID) DO UPDATE SET
            UserName = excluded.UserName,
            UserAge = excluded.UserAge,
            UserPhone = excluded.UserPhone,
            UserPass = excluded.UserPass,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblUser_after_update
    AFTER UPDATE ON tblUser
    FOR EACH ROW
    BEGIN
        INSERT INTO tblUserLog (
            UserName, UserAge, UserPhone, UserPass,
            OldUserName, OldUserAge, OldUserPhone, OldUserPass,
            ActionType, ActionTime
        )
        VALUES (
            NEW.UserName, NEW.UserAge, NEW.UserPhone, NEW.UserPass,
            OLD.UserName, OLD.UserAge, OLD.UserPhone, OLD.UserPass,
            'UPDATE', CURRENT_TIMESTAMP
        );

        INSERT INTO tblUserBackup (UserID, UserName, UserAge, UserPhone, UserPass, LastSynced, IsDeleted)
        VALUES (NEW.UserID, NEW.UserName, NEW.UserAge, NEW.UserPhone, NEW.UserPass, CURRENT_TIMESTAMP, 0)
        ON CONFLICT(UserID) DO UPDATE SET
            UserName = excluded.UserName,
            UserAge = excluded.UserAge,
            UserPhone = excluded.UserPhone,
            UserPass = excluded.UserPass,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblUser_after_delete
    AFTER DELETE ON tblUser
    FOR EACH ROW
    BEGIN
        INSERT INTO tblUserLog (
            UserName, UserAge, UserPhone, UserPass,
            OldUserName, OldUserAge, OldUserPhone, OldUserPass,
            ActionType, ActionTime
        )
        VALUES (
            OLD.UserName, OLD.UserAge, OLD.UserPhone, OLD.UserPass,
            OLD.UserName, OLD.UserAge, OLD.UserPhone, OLD.UserPass,
            'DELETE', CURRENT_TIMESTAMP
        );

        INSERT INTO tblUserBackup (UserID, UserName, UserAge, UserPhone, UserPass, LastSynced, IsDeleted)
        VALUES (OLD.UserID, OLD.UserName, OLD.UserAge, OLD.UserPhone, OLD.UserPass, CURRENT_TIMESTAMP, 1)
        ON CONFLICT(UserID) DO UPDATE SET
            UserName = excluded.UserName,
            UserAge = excluded.UserAge,
            UserPhone = excluded.UserPhone,
            UserPass = excluded.UserPass,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 1;
    END;
    """,
    """
    CREATE TABLE IF NOT EXISTS tblCategoryBackup (
        CatID INTEGER PRIMARY KEY,
        CategoryName TEXT NOT NULL,
        CategoryDesc TEXT NOT NULL,
        LastSynced TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        IsDeleted INTEGER NOT NULL DEFAULT 0
    );
    """,
    "DROP TRIGGER IF EXISTS trg_tblCategory_after_insert;",
    "DROP TRIGGER IF EXISTS trg_tblCategory_after_update;",
    "DROP TRIGGER IF EXISTS trg_tblCategory_after_delete;",
    """
    CREATE TRIGGER trg_tblCategory_after_insert
    AFTER INSERT ON tblCategory
    FOR EACH ROW
    BEGIN
        INSERT INTO tblCategoryLog (
            CatID, CategoryName, CategoryDesc,
            OldCategoryName, OldCategoryDesc,
            ActionType, ActionTime
        )
        VALUES (
            NEW.CatID, NEW.CategoryName, NEW.CategoryDesc,
            NULL, NULL,
            'INSERT', CURRENT_TIMESTAMP
        );

        INSERT INTO tblCategoryBackup (CatID, CategoryName, CategoryDesc, LastSynced, IsDeleted)
        VALUES (NEW.CatID, NEW.CategoryName, NEW.CategoryDesc, CURRENT_TIMESTAMP, 0)
        ON CONFLICT(CatID) DO UPDATE SET
            CategoryName = excluded.CategoryName,
            CategoryDesc = excluded.CategoryDesc,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblCategory_after_update
    AFTER UPDATE ON tblCategory
    FOR EACH ROW
    BEGIN
        INSERT INTO tblCategoryLog (
            CatID, CategoryName, CategoryDesc,
            OldCategoryName, OldCategoryDesc,
            ActionType, ActionTime
        )
        VALUES (
            NEW.CatID, NEW.CategoryName, NEW.CategoryDesc,
            OLD.CategoryName, OLD.CategoryDesc,
            'UPDATE', CURRENT_TIMESTAMP
        );

        INSERT INTO tblCategoryBackup (CatID, CategoryName, CategoryDesc, LastSynced, IsDeleted)
        VALUES (NEW.CatID, NEW.CategoryName, NEW.CategoryDesc, CURRENT_TIMESTAMP, 0)
        ON CONFLICT(CatID) DO UPDATE SET
            CategoryName = excluded.CategoryName,
            CategoryDesc = excluded.CategoryDesc,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblCategory_after_delete
    AFTER DELETE ON tblCategory
    FOR EACH ROW
    BEGIN
        INSERT INTO tblCategoryLog (
            CatID, CategoryName, CategoryDesc,
            OldCategoryName, OldCategoryDesc,
            ActionType, ActionTime
        )
        VALUES (
            OLD.CatID, OLD.CategoryName, OLD.CategoryDesc,
            OLD.CategoryName, OLD.CategoryDesc,
            'DELETE', CURRENT_TIMESTAMP
        );

        INSERT INTO tblCategoryBackup (CatID, CategoryName, CategoryDesc, LastSynced, IsDeleted)
        VALUES (OLD.CatID, OLD.CategoryName, OLD.CategoryDesc, CURRENT_TIMESTAMP, 1)
        ON CONFLICT(CatID) DO UPDATE SET
            CategoryName = excluded.CategoryName,
            CategoryDesc = excluded.CategoryDesc,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 1;
    END;
    """,
    """
    CREATE TABLE IF NOT EXISTS tblProductBackup (
        ProdID INTEGER PRIMARY KEY,
        ProdName TEXT NOT NULL,
        ProdCatID INTEGER NOT NULL,
        ProdPrice NUMERIC NOT NULL,
        ProdQty INTEGER NOT NULL,
        Description TEXT,
        BannerUrl TEXT,
        Platform TEXT,
        TokenPrice INTEGER,
        IsFeatured INTEGER NOT NULL DEFAULT 0,
        IsActive INTEGER NOT NULL DEFAULT 1,
        LastSynced TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        IsDeleted INTEGER NOT NULL DEFAULT 0
    );
    """,
    "DROP TRIGGER IF EXISTS trg_tblProduct_after_insert;",
    "DROP TRIGGER IF EXISTS trg_tblProduct_after_update;",
    "DROP TRIGGER IF EXISTS trg_tblProduct_after_delete;",
    """
    CREATE TRIGGER trg_tblProduct_after_insert
    AFTER INSERT ON tblProduct
    FOR EACH ROW
    BEGIN
        INSERT INTO tblProductLog (
            ProdName, ProdCatID, ProdPrice, ProdQty, Description, BannerUrl, Platform, TokenPrice, IsFeatured, IsActive,
            OldProdName, OldProdPrice, OldProdQty, OldDescription, OldBannerUrl, OldPlatform, OldTokenPrice, OldIsFeatured, OldIsActive,
            ActionType, ActionTime
        )
        VALUES (
            NEW.ProdName, NEW.ProdCatID, NEW.ProdPrice, NEW.ProdQty, NEW.Description, NEW.BannerUrl, NEW.Platform, NEW.TokenPrice, NEW.IsFeatured, NEW.IsActive,
            NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL,
            'INSERT', CURRENT_TIMESTAMP
        );

        INSERT OR REPLACE INTO tblProductBackup (ProdID, ProdName, ProdCatID, ProdPrice, ProdQty, Description, BannerUrl, Platform, TokenPrice, IsFeatured, IsActive, LastSynced, IsDeleted)
        VALUES (NEW.ProdID, NEW.ProdName, NEW.ProdCatID, NEW.ProdPrice, NEW.ProdQty, NEW.Description, NEW.BannerUrl, NEW.Platform, NEW.TokenPrice, NEW.IsFeatured, NEW.IsActive, CURRENT_TIMESTAMP, 0);
    END;
    """,
    """
    CREATE TRIGGER trg_tblProduct_after_update
    AFTER UPDATE ON tblProduct
    FOR EACH ROW
    BEGIN
        INSERT INTO tblProductLog (
            ProdName, ProdCatID, ProdPrice, ProdQty, Description, BannerUrl, Platform, TokenPrice, IsFeatured, IsActive,
            OldProdName, OldProdPrice, OldProdQty, OldDescription, OldBannerUrl, OldPlatform, OldTokenPrice, OldIsFeatured, OldIsActive,
            ActionType, ActionTime
        )
        VALUES (
            NEW.ProdName, NEW.ProdCatID, NEW.ProdPrice, NEW.ProdQty, NEW.Description, NEW.BannerUrl, NEW.Platform, NEW.TokenPrice, NEW.IsFeatured, NEW.IsActive,
            OLD.ProdName, OLD.ProdPrice, OLD.ProdQty, OLD.Description, OLD.BannerUrl, OLD.Platform, OLD.TokenPrice, OLD.IsFeatured, OLD.IsActive,
            'UPDATE', CURRENT_TIMESTAMP
        );

        INSERT OR REPLACE INTO tblProductBackup (ProdID, ProdName, ProdCatID, ProdPrice, ProdQty, Description, BannerUrl, Platform, TokenPrice, IsFeatured, IsActive, LastSynced, IsDeleted)
        VALUES (NEW.ProdID, NEW.ProdName, NEW.ProdCatID, NEW.ProdPrice, NEW.ProdQty, NEW.Description, NEW.BannerUrl, NEW.Platform, NEW.TokenPrice, NEW.IsFeatured, NEW.IsActive, CURRENT_TIMESTAMP, 0);
    END;
    """,
    """
    CREATE TRIGGER trg_tblProduct_after_delete
    AFTER DELETE ON tblProduct
    FOR EACH ROW
    BEGIN
        INSERT INTO tblProductLog (
            ProdName, ProdCatID, ProdPrice, ProdQty, Description, BannerUrl, Platform, TokenPrice, IsFeatured, IsActive,
            OldProdName, OldProdPrice, OldProdQty, OldDescription, OldBannerUrl, OldPlatform, OldTokenPrice, OldIsFeatured, OldIsActive,
            ActionType, ActionTime
        )
        VALUES (
            OLD.ProdName, OLD.ProdCatID, OLD.ProdPrice, OLD.ProdQty, OLD.Description, OLD.BannerUrl, OLD.Platform, OLD.TokenPrice, OLD.IsFeatured, OLD.IsActive,
            OLD.ProdName, OLD.ProdPrice, OLD.ProdQty, OLD.Description, OLD.BannerUrl, OLD.Platform, OLD.TokenPrice, OLD.IsFeatured, OLD.IsActive,
            'DELETE', CURRENT_TIMESTAMP
        );

        INSERT OR REPLACE INTO tblProductBackup (ProdID, ProdName, ProdCatID, ProdPrice, ProdQty, Description, BannerUrl, Platform, TokenPrice, IsFeatured, IsActive, LastSynced, IsDeleted)
        VALUES (OLD.ProdID, OLD.ProdName, OLD.ProdCatID, OLD.ProdPrice, OLD.ProdQty, OLD.Description, OLD.BannerUrl, OLD.Platform, OLD.TokenPrice, OLD.IsFeatured, OLD.IsActive, CURRENT_TIMESTAMP, 1);
    END;
    """,
    """
    CREATE TABLE IF NOT EXISTS tblBillBackup (
        Bill_ID INTEGER PRIMARY KEY,
        UserID INTEGER NOT NULL,
        SellDate TEXT NOT NULL,
        TotalAmt NUMERIC NOT NULL,
        LastSynced TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        IsDeleted INTEGER NOT NULL DEFAULT 0
    );
    """,
    "DROP TRIGGER IF EXISTS trg_tblBill_after_insert;",
    "DROP TRIGGER IF EXISTS trg_tblBill_after_update;",
    "DROP TRIGGER IF EXISTS trg_tblBill_after_delete;",
    """
    CREATE TRIGGER trg_tblBill_after_insert
    AFTER INSERT ON tblBill
    FOR EACH ROW
    BEGIN
        INSERT INTO tblBillLog (
            Bill_ID, UserID, SellDate, TotalAmt,
            ActionType, ActionTime
        )
        VALUES (
            NEW.Bill_ID, NEW.UserID, NEW.SellDate, NEW.TotalAmt,
            'INSERT', CURRENT_TIMESTAMP
        );

        INSERT INTO tblBillBackup (Bill_ID, UserID, SellDate, TotalAmt, LastSynced, IsDeleted)
        VALUES (NEW.Bill_ID, NEW.UserID, NEW.SellDate, NEW.TotalAmt, CURRENT_TIMESTAMP, 0)
        ON CONFLICT(Bill_ID) DO UPDATE SET
            UserID = excluded.UserID,
            SellDate = excluded.SellDate,
            TotalAmt = excluded.TotalAmt,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblBill_after_update
    AFTER UPDATE ON tblBill
    FOR EACH ROW
    BEGIN
        INSERT INTO tblBillLog (
            Bill_ID, UserID, SellDate, TotalAmt,
            ActionType, ActionTime
        )
        VALUES (
            NEW.Bill_ID, NEW.UserID, NEW.SellDate, NEW.TotalAmt,
            'UPDATE', CURRENT_TIMESTAMP
        );

        INSERT INTO tblBillBackup (Bill_ID, UserID, SellDate, TotalAmt, LastSynced, IsDeleted)
        VALUES (NEW.Bill_ID, NEW.UserID, NEW.SellDate, NEW.TotalAmt, CURRENT_TIMESTAMP, 0)
        ON CONFLICT(Bill_ID) DO UPDATE SET
            UserID = excluded.UserID,
            SellDate = excluded.SellDate,
            TotalAmt = excluded.TotalAmt,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblBill_after_delete
    AFTER DELETE ON tblBill
    FOR EACH ROW
    BEGIN
        INSERT INTO tblBillLog (
            Bill_ID, UserID, SellDate, TotalAmt,
            ActionType, ActionTime
        )
        VALUES (
            OLD.Bill_ID, OLD.UserID, OLD.SellDate, OLD.TotalAmt,
            'DELETE', CURRENT_TIMESTAMP
        );

        INSERT INTO tblBillBackup (Bill_ID, UserID, SellDate, TotalAmt, LastSynced, IsDeleted)
        VALUES (OLD.Bill_ID, OLD.UserID, OLD.SellDate, OLD.TotalAmt, CURRENT_TIMESTAMP, 1)
        ON CONFLICT(Bill_ID) DO UPDATE SET
            UserID = excluded.UserID,
            SellDate = excluded.SellDate,
            TotalAmt = excluded.TotalAmt,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 1;
    END;
    """,
    """
    CREATE TABLE IF NOT EXISTS tblAppInfoBackup (
        ProductName TEXT PRIMARY KEY,
        Version TEXT NOT NULL,
        Company TEXT NOT NULL,
        Copyright TEXT NOT NULL,
        Description TEXT,
        LastSynced TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        IsDeleted INTEGER NOT NULL DEFAULT 0
    );
    """,
    "DROP TRIGGER IF EXISTS trg_tblAppInfo_after_insert;",
    "DROP TRIGGER IF EXISTS trg_tblAppInfo_after_update;",
    "DROP TRIGGER IF EXISTS trg_tblAppInfo_after_delete;",
    """
    CREATE TRIGGER trg_tblAppInfo_after_insert
    AFTER INSERT ON tblAppInfo
    FOR EACH ROW
    BEGIN
        INSERT INTO tblAppInfoBackup (
            ProductName, Version, Company, Copyright, Description,
            LastSynced, IsDeleted
        )
        VALUES (
            NEW.ProductName, NEW.Version, NEW.Company, NEW.Copyright, NEW.Description,
            CURRENT_TIMESTAMP, 0
        )
        ON CONFLICT(ProductName) DO UPDATE SET
            Version = excluded.Version,
            Company = excluded.Company,
            Copyright = excluded.Copyright,
            Description = excluded.Description,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblAppInfo_after_update
    AFTER UPDATE ON tblAppInfo
    FOR EACH ROW
    BEGIN
        INSERT INTO tblAppInfoBackup (
            ProductName, Version, Company, Copyright, Description,
            LastSynced, IsDeleted
        )
        VALUES (
            NEW.ProductName, NEW.Version, NEW.Company, NEW.Copyright, NEW.Description,
            CURRENT_TIMESTAMP, 0
        )
        ON CONFLICT(ProductName) DO UPDATE SET
            Version = excluded.Version,
            Company = excluded.Company,
            Copyright = excluded.Copyright,
            Description = excluded.Description,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 0;
    END;
    """,
    """
    CREATE TRIGGER trg_tblAppInfo_after_delete
    AFTER DELETE ON tblAppInfo
    FOR EACH ROW
    BEGIN
        INSERT INTO tblAppInfoBackup (
            ProductName, Version, Company, Copyright, Description,
            LastSynced, IsDeleted
        )
        VALUES (
            OLD.ProductName, OLD.Version, OLD.Company, OLD.Copyright, OLD.Description,
            CURRENT_TIMESTAMP, 1
        )
        ON CONFLICT(ProductName) DO UPDATE SET
            Version = excluded.Version,
            Company = excluded.Company,
            Copyright = excluded.Copyright,
            Description = excluded.Description,
            LastSynced = CURRENT_TIMESTAMP,
            IsDeleted = 1;
    END;
    """,
]


def apply_triggers() -> None:
    """Create backup tables and triggers for automated auditing and recovery."""
    with engine.begin() as connection:
        ensure_columns(connection)
        for statement in STATEMENTS:
            connection.execute(text(statement))
    print("Database triggers and backup tables configured.")


if __name__ == "__main__":
    apply_triggers()
