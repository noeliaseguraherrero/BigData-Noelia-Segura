USE AdventureWorksLT;
GO

CREATE OR ALTER PROCEDURE dbo.usp_GetCustomerOrderSummary
    @CustomerID INT = NULL
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY
        ;WITH OrderTotals AS
        (
            SELECT
                SalesOrderHeader.SalesOrderID,
                SalesOrderHeader.CustomerID,
                SalesOrderHeader.OrderDate,
                SalesOrderHeader.TotalDue
            FROM SalesLT.SalesOrderHeader
            INNER JOIN SalesLT.SalesOrderDetail
                ON SalesOrderHeader.SalesOrderID =
                   SalesOrderDetail.SalesOrderID
            GROUP BY
                SalesOrderHeader.SalesOrderID,
                SalesOrderHeader.CustomerID,
                SalesOrderHeader.OrderDate,
                SalesOrderHeader.TotalDue
        )
        SELECT
            Customer.CustomerID,
            Customer.FirstName + N' ' + Customer.LastName AS CustomerName,
            COUNT(OrderTotals.SalesOrderID) AS TotalNumberOfOrders,
            COALESCE(SUM(OrderTotals.TotalDue), 0.00) AS TotalOrderAmount,
            MAX(OrderTotals.OrderDate) AS LastOrderDate
        FROM SalesLT.Customer AS Customer
        LEFT JOIN OrderTotals
            ON Customer.CustomerID = OrderTotals.CustomerID
        WHERE @CustomerID IS NULL
           OR Customer.CustomerID = @CustomerID
        GROUP BY
            Customer.CustomerID,
            Customer.FirstName,
            Customer.LastName
        ORDER BY
            Customer.CustomerID;
    END TRY
    BEGIN CATCH
        THROW;
    END CATCH;
END;
GO