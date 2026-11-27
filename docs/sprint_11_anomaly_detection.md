# Sprint 11 – Anomaly Detection & Business Strategy

## 1. Objective
Identify unusual patterns and inconsistencies in inventory, stock movements, invoices and payments.

## 2. Key Findings

### Inventory Anomaly
- Total inventory records: 180
- Excess stock records: 180 (100%)
- Average current stock: 107,240
- Average maximum stock: 322
- Highest current stock: 121,013
- Average current stock is approximately 333 times the average maximum stock.

This indicates a potential inventory data or stock-threshold issue requiring further validation.

### Stock Movement Anomaly
The five highest product-branch movement quantities were:

| Branch | Product | Movements | Quantity |
|---|---|---:|---:|
| DEL001 | P012 | 1,337 | 131,994 |
| DEL001 | P019 | 1,347 | 131,139 |
| HYD001 | P002 | 1,244 | 131,060 |
| DEL001 | P007 | 1,300 | 130,834 |
| CHN001 | P014 | 1,519 | 130,219 |

These combinations should be reviewed for unusual movement volumes.

### Invoice and Payment Data Quality
- 196 unique invoice IDs appeared repeatedly.
- 201 unique payment IDs appeared repeatedly.
- These repeated identifiers require verification against business rules before being treated as confirmed errors.

### Inventory and Ledger Reconciliation
- 166 product-branch balances matched the latest ledger.
- 14 balances showed differences.
- The largest recorded difference was for P025 at HYD001, with a difference of -515.

## 3. Business Recommendations
1. Verify inventory quantities and maximum stock thresholds.
2. Investigate high-volume stock movement combinations.
3. Reconcile inventory records with the stock ledger.
4. Review repeated invoice and payment identifiers.
5. Improve regular inventory and transaction monitoring.

## 4. Conclusion
The analysis identified potential inventory anomalies, high stock movement combinations and transaction identifier issues. These findings can help improve inventory accuracy, warehouse monitoring and financial data quality.

## 5. Tools Used
- Python
- Pandas
- CSV datasets
- VS Code