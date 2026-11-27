
# Heavy Supplier Analytics — Data Model

```mermaid
flowchart TD
    SUP[suppliers] --> POH[purchase_orders_header]
    POH --> POL[purchase_orders_lines]
    PROD[products] --> POL
    PROD --> INV[inventory_master]
    BR[branches] --> INV
    PROD --> SL[stock_ledger]
    BR --> SL
    CUST[customers] --> SOH[sales_orders_header]
    BR --> SOH
    SOH --> SOL[sales_orders_lines]
    PROD --> SOL
    SOH --> INVOICE[invoices]
    INVOICE --> PAY[payments]
```
## Data Model Explanation

The project uses related tables to connect suppliers, purchase orders, products, branches, customers, sales orders, invoices and payments.

- **Primary Key:** A unique ID used to identify each record.
- **Foreign Key:** An ID used to connect one table with another.
- **Purpose:** These relationships help combine data and perform sales, inventory, supplier and payment analysis.

## Data Integration Validation

The following table relationships were checked using Python and Pandas:

- Products and Inventory: 180 matching records.
- Branches and Inventory: 180 matching records.
- Customers and Sales Orders: 20,000 matching records.
- Suppliers and Purchase Orders: 24,000 matching records.
- Purchase Order Headers and Lines: 155,495 matching records.
- Sales Order Headers and Lines: 130,402 matching records.

**Result:** All checked relationships passed with zero unmatched IDs.

**Conclusion:** The tested datasets are successfully connected through their common IDs and are ready for further analysis.