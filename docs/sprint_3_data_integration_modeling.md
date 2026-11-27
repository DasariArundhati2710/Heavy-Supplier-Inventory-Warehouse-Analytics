# Sprint 3 – Data Integration & Data Modeling

## Objective
To connect the cleaned datasets and establish relationships between suppliers, products, branches, customers, purchase orders, sales orders, inventory, stock movements, invoices, and payments.

## Tools Used
- Python
- Pandas
- CSV datasets
- VS Code

## Work Completed
1. Reviewed the cleaned datasets and identified their common ID columns.
2. Connected related datasets using primary and foreign key relationships.
3. Created a structured data model to support analysis across different business areas.
4. Validated the relationships using Python.
5. Checked for unmatched records in the important dataset relationships.

## Key Relationships Validated

| Relationship | Records checked |
|---|---:|
| Products → Inventory | 180 |
| Branches → Inventory | 180 |
| Customers → Sales Orders | 20,000 |
| Suppliers → Purchase Orders | 24,000 |
| Purchase Order Headers → Lines | 155,495 |
| Sales Order Headers → Lines | 130,402 |

The relationship validation completed successfully, with zero unmatched records in the checked relationships.

## Outcome
The datasets were organized into a connected data model. This made it possible to perform sales, inventory, supplier, customer, and warehouse analysis using related information.

## Deliverables
- `data_model.md`
- `table_relationships.md`
- `validate_relationships.py`
- Relationship validation results

## Conclusion
Sprint 3 established the data integration foundation for the project. The connected datasets were then used in the following analytical sprints and Power BI dashboards.