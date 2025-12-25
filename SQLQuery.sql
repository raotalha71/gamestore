-- ====================
-- Admin Table
-- ====================
CREATE TABLE tblAdmin
(
    AdminID NVARCHAR(50) PRIMARY KEY,
    [Password] NVARCHAR(50),
    FullName NVARCHAR(50)
);
insert into tblAdmin values ('owner','1234','ownerName');
CREATE PROCEDURE spAddAdmin
(
    @AdminID NVARCHAR(50),
    @Password NVARCHAR(50),
    @FullName NVARCHAR(50)
)
AS
BEGIN
    INSERT INTO tblAdmin (AdminID, [Password], FullName)
    VALUES (@AdminID, @Password, @FullName)
END;

CREATE PROCEDURE spUpdateAdmin
(
    @AdminID NVARCHAR(50),
    @Password NVARCHAR(50),
    @FullName NVARCHAR(50)
)
AS
BEGIN
    UPDATE tblAdmin
    SET [Password] = @Password, FullName = @FullName
    WHERE AdminID = @AdminID
END;

CREATE PROCEDURE spDeleteAdmin
(
    @AdminID NVARCHAR(50)
)
AS
BEGIN
    DELETE FROM tblAdmin WHERE AdminID = @AdminID
END;

-- ====================
-- User Table
-- ====================
CREATE TABLE tblUser
(
    UserID INT IDENTITY(1,1) PRIMARY KEY,
    UserName NVARCHAR(50) UNIQUE,
    UserAge INT,
    UserPhone NVARCHAR(15),
    UserPass NVARCHAR(50)
);

CREATE PROCEDURE spUserInsert
(
    @UserName NVARCHAR(50),
    @UserAge INT,
    @UserPhone NVARCHAR(15),
    @UserPass NVARCHAR(50)
)
AS
BEGIN
    INSERT INTO tblUser (UserName, UserAge, UserPhone, UserPass)
    VALUES (@UserName, @UserAge, @UserPhone, @UserPass)
END;

CREATE PROCEDURE spUserUpadte
(
    @UserID INT,
    @UserName NVARCHAR(50),
    @UserAge INT,
    @UserPhone NVARCHAR(15),
    @UserPass NVARCHAR(50)
)
AS
BEGIN
    UPDATE tblUser
    SET UserName = @UserName, UserAge = @UserAge, UserPhone = @UserPhone, UserPass = @UserPass
    WHERE UserID = @UserID
END;

CREATE PROCEDURE spUserDelete
(
    @UserID INT
)
AS
BEGIN
    DELETE FROM tblUser WHERE UserID = @UserID
END;

-- ====================
-- Category Table
-- ====================
CREATE TABLE tblCategory
(
    CatID INT IDENTITY(1,1) PRIMARY KEY,
    CategoryName NVARCHAR(50),
    CategoryDesc NVARCHAR(50)
);

CREATE PROCEDURE spCatInsert
(
    @CategoryName NVARCHAR(50),
    @CategoryDesc NVARCHAR(50)
)
AS
BEGIN
    INSERT INTO tblCategory (CategoryName, CategoryDesc)
    VALUES (@CategoryName, @CategoryDesc)
END;

CREATE PROCEDURE spCatUpdate
(
    @CatID INT,
    @CategoryName NVARCHAR(50),
    @CategoryDesc NVARCHAR(50)
)
AS
BEGIN
    UPDATE tblCategory
    SET CategoryName = @CategoryName, CategoryDesc = @CategoryDesc
    WHERE CatID = @CatID
END;

CREATE PROCEDURE spCatDelete
(
    @CatID INT
)
AS
BEGIN
    DELETE FROM tblCategory WHERE CatID = @CatID
END;

-- ====================
-- Product Table
-- ====================
CREATE TABLE tblProduct
(
    ProdID INT IDENTITY(1,1) PRIMARY KEY,
    ProdName NVARCHAR(50),
    ProdCatID INT,
    ProdPrice DECIMAL(10,2),
    ProdQty INT
);

CREATE PROCEDURE spInsertProduct
(
    @ProdName NVARCHAR(50),
    @ProdCatID INT,
    @ProdPrice DECIMAL(10,2),
    @ProdQty INT
)
AS
BEGIN
    INSERT INTO tblProduct (ProdName, ProdCatID, ProdPrice, ProdQty)
    VALUES (@ProdName, @ProdCatID, @ProdPrice, @ProdQty)
END;

CREATE PROCEDURE spUpdateProduct
(
    @ProdID INT,
    @ProdName NVARCHAR(50),
    @ProdCatID INT,
    @ProdPrice DECIMAL(10,2),
    @ProdQty INT
)
AS
BEGIN
    UPDATE tblProduct
    SET ProdName = @ProdName, ProdCatID = @ProdCatID,
        ProdPrice = @ProdPrice, ProdQty = @ProdQty
    WHERE ProdID = @ProdID
END;

CREATE PROCEDURE spDeleteProduct
(
    @ProdID INT
)
AS
BEGIN
    DELETE FROM tblProduct WHERE ProdID = @ProdID
END;

CREATE PROCEDURE spGetCategory
AS
BEGIN
    SELECT CatID, CategoryName FROM tblCategory ORDER BY CategoryName
END;

CREATE PROCEDURE spCheckDuplicateProduct
(
    @ProdName NVARCHAR(50),
    @ProdCatID INT
)
AS
BEGIN
    SELECT ProdName FROM tblProduct WHERE ProdName = @ProdName AND ProdCatID = @ProdCatID
END;

CREATE PROCEDURE spGetAllProductList
AS
BEGIN
    SELECT 
        p.ProdID, p.ProdName, c.CategoryName,
        p.ProdCatID AS CategoryID, p.ProdPrice, p.ProdQty
    FROM tblProduct p
    INNER JOIN tblCategory c ON p.ProdCatID = c.CatID
    ORDER BY p.ProdName
END;

CREATE PROCEDURE spGetAllProductList_SearchByCat
(
    @ProdCatID INT
)
AS
BEGIN
    SELECT 
        p.ProdID, p.ProdName, c.CategoryName,
        p.ProdCatID AS CategoryID, p.ProdPrice, p.ProdQty
    FROM tblProduct p
    INNER JOIN tblCategory c ON p.ProdCatID = c.CatID
    WHERE p.ProdCatID = @ProdCatID
    ORDER BY p.ProdName
END;

-- ====================
-- Billing Table
-- ====================
CREATE TABLE tblBill
(
    Bill_ID INT IDENTITY(1,1) PRIMARY KEY,
    UserID NVARCHAR(50),
    SellDate NVARCHAR(50),
    TotalAmt DECIMAL(18,2)
);

CREATE PROCEDURE spInsertBill
(
    @UserID NVARCHAR(50),
    @SellDate NVARCHAR(50),
    @TotalAmt DECIMAL(18,2)
)
AS
BEGIN
    INSERT INTO tblBill (UserID, SellDate, TotalAmt)
    VALUES (@UserID, @SellDate, @TotalAmt)
END;

CREATE PROCEDURE spGetBillList
AS
BEGIN
    SELECT Bill_ID, UserID, SellDate, TotalAmt
    FROM tblBill ORDER BY Bill_ID DESC
END;

-- ====================
-- Product Logs
-- ====================
CREATE TABLE tblProductLog
(
    LogID INT IDENTITY(1,1) PRIMARY KEY,
    ProdName NVARCHAR(100),
    ProdCatID INT,
    ProdPrice DECIMAL(10,2),
    ProdQty INT,
    OldProdName NVARCHAR(100),
    OldProdPrice DECIMAL(10,2),
    OldProdQty INT,
    ActionType NVARCHAR(10),
    ActionTime DATETIME DEFAULT GETDATE()
);

CREATE TRIGGER trg_LogProductInsert
ON tblProduct
AFTER INSERT
AS
BEGIN
    INSERT INTO tblProductLog (ProdName, ProdCatID, ProdPrice, ProdQty, ActionType)
    SELECT ProdName, ProdCatID, ProdPrice, ProdQty, 'Insert'
    FROM inserted;
END;

CREATE TRIGGER trg_LogProductUpdate
ON tblProduct
AFTER UPDATE
AS
BEGIN
    INSERT INTO tblProductLog (ProdName, ProdCatID, ProdPrice, ProdQty,
                               OldProdName, OldProdPrice, OldProdQty, ActionType)
    SELECT i.ProdName, i.ProdCatID, i.ProdPrice, i.ProdQty,
           d.ProdName, d.ProdPrice, d.ProdQty, 'Update'
    FROM inserted i
    INNER JOIN deleted d ON i.ProdID = d.ProdID;
END;

CREATE TRIGGER trg_LogProductDelete
ON tblProduct
AFTER DELETE
AS
BEGIN
    INSERT INTO tblProductLog (ProdName, ProdCatID, ProdPrice, ProdQty, ActionType)
    SELECT d.ProdName, d.ProdCatID, d.ProdPrice, d.ProdQty, 'Delete'
    FROM deleted d;
END;

-- ====================
-- User Logs
-- ====================
CREATE TABLE tblUserLog
(
    LogID INT IDENTITY(1,1) PRIMARY KEY,
    UserName NVARCHAR(100),
    UserAge INT,
    UserPhone NVARCHAR(15),
    UserPass NVARCHAR(100),
    OldUserName NVARCHAR(100),
    OldUserAge INT,
    OldUserPhone NVARCHAR(15),
    OldUserPass NVARCHAR(100),
    ActionType NVARCHAR(10),
    ActionTime DATETIME DEFAULT GETDATE()
);

CREATE TRIGGER trg_LogUserInsert
ON tblUser
AFTER INSERT
AS
BEGIN
    INSERT INTO tblUserLog (UserName, UserAge, UserPhone, UserPass, ActionType)
    SELECT UserName, UserAge, UserPhone, UserPass, 'Insert'
    FROM inserted;
END;

CREATE TRIGGER trg_LogUserUpdate
ON tblUser
AFTER UPDATE
AS
BEGIN
    INSERT INTO tblUserLog (UserName, UserAge, UserPhone, UserPass,
                            OldUserName, OldUserAge, OldUserPhone, OldUserPass, ActionType)
    SELECT i.UserName, i.UserAge, i.UserPhone, i.UserPass,
           d.UserName, d.UserAge, d.UserPhone, d.UserPass, 'Update'
    FROM inserted i
    INNER JOIN deleted d ON i.UserID = d.UserID;
END;

CREATE TRIGGER trg_LogUserDelete
ON tblUser
AFTER DELETE
AS
BEGIN
    INSERT INTO tblUserLog (UserName, UserAge, UserPhone, UserPass, ActionType)
    SELECT d.UserName, d.UserAge, d.UserPhone, d.UserPass, 'Delete'
    FROM deleted d;
END;
-- ====================
-- Bill Logs
-- ====================
CREATE TABLE tblBillLog
(
    LogID INT IDENTITY(1,1) PRIMARY KEY,
    Bill_ID INT,
    UserID NVARCHAR(50),
    SellDate NVARCHAR(50),
    TotalAmt DECIMAL(18,2),
    ActionType NVARCHAR(10),  -- e.g., 'Insert'
    ActionTime DATETIME DEFAULT GETDATE()
);

CREATE TRIGGER trg_LogBillInsert
ON tblBill
AFTER INSERT
AS
BEGIN
    INSERT INTO tblBillLog (Bill_ID, UserID, SellDate, TotalAmt, ActionType)
    SELECT Bill_ID, UserID, SellDate, TotalAmt, 'Insert'
    FROM inserted;
END;

-- ====================
-- Category Log
-- ====================

CREATE TABLE tblCategoryLog
(
    LogID INT IDENTITY(1,1) PRIMARY KEY,
    CatID INT,
    CategoryName NVARCHAR(50),
    CategoryDesc NVARCHAR(50),
    OldCategoryName NVARCHAR(50),
    OldCategoryDesc NVARCHAR(50),
    ActionType NVARCHAR(10),
    ActionTime DATETIME DEFAULT GETDATE()
);

CREATE TRIGGER trg_LogCategoryInsert
ON tblCategory
AFTER INSERT
AS
BEGIN
    INSERT INTO tblCategoryLog (CatID, CategoryName, CategoryDesc, ActionType)
    SELECT CatID, CategoryName, CategoryDesc, 'Insert'
    FROM inserted;
END;

CREATE TRIGGER trg_LogCategoryUpdate
ON tblCategory
AFTER UPDATE
AS
BEGIN
    INSERT INTO tblCategoryLog (
        CatID, CategoryName, CategoryDesc,
        OldCategoryName, OldCategoryDesc, ActionType)
    SELECT 
        i.CatID, i.CategoryName, i.CategoryDesc,
        d.CategoryName, d.CategoryDesc, 'Update'
    FROM inserted i
    INNER JOIN deleted d ON i.CatID = d.CatID;
END;

CREATE TRIGGER trg_LogCategoryDelete
ON tblCategory
AFTER DELETE
AS
BEGIN
    INSERT INTO tblCategoryLog (CatID, CategoryName, CategoryDesc, ActionType)
    SELECT CatID, CategoryName, CategoryDesc, 'Delete'
    FROM deleted;
END;

-- ====================
-- Admin Logs
-- ====================

CREATE TABLE tblAdminLog (
    LogID INT IDENTITY(1,1) PRIMARY KEY,
    AdminID NVARCHAR(50),
    Password NVARCHAR(50),
    FullName NVARCHAR(100),
    OldPassword NVARCHAR(50),
    OldFullName NVARCHAR(100),
    ActionType NVARCHAR(10),
    ActionTime DATETIME DEFAULT GETDATE()
);

CREATE TRIGGER trg_AdminInsert
ON tblAdmin
AFTER INSERT
AS
BEGIN
    INSERT INTO tblAdminLog (AdminID, Password, FullName, ActionType)
    SELECT AdminID, Password, FullName, 'Insert'
    FROM inserted;
END;

CREATE TRIGGER trg_AdminUpdate
ON tblAdmin
AFTER UPDATE
AS
BEGIN
    INSERT INTO tblAdminLog (
        AdminID, Password, FullName, OldPassword, OldFullName, ActionType
    )
    SELECT 
        i.AdminID, i.Password, i.FullName,
        d.Password, d.FullName,
        'Update'
    FROM inserted i
    INNER JOIN deleted d ON i.AdminID = d.AdminID;
END;

CREATE TRIGGER trg_AdminDelete
ON tblAdmin
AFTER DELETE
AS
BEGIN
    INSERT INTO tblAdminLog (AdminID, Password, FullName, ActionType)
    SELECT AdminID, Password, FullName, 'Delete'
    FROM deleted;
END;

-- ====================
-- App Info
-- ====================
CREATE TABLE tblAppInfo (
    ProductName NVARCHAR(100),
    Version NVARCHAR(50),
    Company NVARCHAR(100),
    Copyright NVARCHAR(100),
    Description NVARCHAR(MAX)
);
INSERT INTO tblAppInfo VALUES
('Game Store App', '1.0.0', 'FAST', '© 2025', 'This is a mini game store application to handle purchase of games and manage customers.');


