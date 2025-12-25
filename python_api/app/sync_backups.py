from sqlalchemy import text

from app.core.database import engine

SYNC_STATEMENTS = [
    """
    INSERT OR REPLACE INTO tblAdminBackup (AdminID, Password, FullName, LastSynced, IsDeleted)
    SELECT AdminID, Password, FullName, CURRENT_TIMESTAMP, 0
    FROM tblAdmin;
    """,
    """
    INSERT OR REPLACE INTO tblUserBackup (UserID, UserName, UserAge, UserPhone, UserPass, LastSynced, IsDeleted)
    SELECT UserID, UserName, UserAge, UserPhone, UserPass, CURRENT_TIMESTAMP, 0
    FROM tblUser;
    """,
    """
    INSERT OR REPLACE INTO tblCategoryBackup (CatID, CategoryName, CategoryDesc, LastSynced, IsDeleted)
    SELECT CatID, CategoryName, CategoryDesc, CURRENT_TIMESTAMP, 0
    FROM tblCategory;
    """,
    """
    INSERT OR REPLACE INTO tblProductBackup (
         ProdID, ProdName, ProdCatID, ProdPrice, ProdQty,
         Description, BannerUrl, Platform, TokenPrice, IsFeatured, IsActive,
        LastSynced, IsDeleted
    )
    SELECT ProdID, ProdName, ProdCatID, ProdPrice, ProdQty,
            Description, BannerUrl, Platform, TokenPrice, IsFeatured, IsActive,
           CURRENT_TIMESTAMP, 0
    FROM tblProduct;
    """,
    """
    INSERT OR REPLACE INTO tblBillBackup (Bill_ID, UserID, SellDate, TotalAmt, LastSynced, IsDeleted)
    SELECT Bill_ID, UserID, SellDate, TotalAmt, CURRENT_TIMESTAMP, 0
    FROM tblBill;
    """,
    """
    INSERT OR REPLACE INTO tblAppInfoBackup (ProductName, Version, Company, Copyright, Description, LastSynced, IsDeleted)
    SELECT ProductName, Version, Company, Copyright, Description, CURRENT_TIMESTAMP, 0
    FROM tblAppInfo;
    """,
]


def sync_backups() -> None:
    """Ensure backup tables contain current data from main tables."""
    with engine.begin() as connection:
        for statement in SYNC_STATEMENTS:
            connection.execute(text(statement))
    print("Backup tables synchronized with primary tables.")


if __name__ == "__main__":
    sync_backups()
