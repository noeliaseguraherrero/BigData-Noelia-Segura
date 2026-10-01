USE AdventureWorksLT;
GO

/*
    View: vw_ProductSalesAnalysis
    Purpose: Summarize product sales performance.
    Author: Noelia Segura
*/
CREATE OR ALTER VIEW SalesLT.vw_ProductSalesAnalysis
AS
SELECT
    Product.ProductID,
    Product.Name AS ProductName,
    ProductCategory.Name AS ProductCategory,
    SUM(SalesOrderDetail.OrderQty) AS TotalQuantitySold,
    SUM(SalesOrderDetail.LineTotal) AS TotalRevenue,
    AVG(SalesOrderDetail.UnitPrice) AS AverageSalePrice,
    COUNT(DISTINCT SalesOrderDetail.SalesOrderID) AS NumberOfOrders
FROM SalesLT.Product AS Product
INNER JOIN SalesLT.ProductCategory AS ProductCategory
    ON Product.ProductCategoryID = ProductCategory.ProductCategoryID
INNER JOIN SalesLT.SalesOrderDetail AS SalesOrderDetail
    ON Product.ProductID = SalesOrderDetail.ProductID
GROUP BY
    Product.ProductID,
    Product.Name,
    ProductCategory.Name;
GO