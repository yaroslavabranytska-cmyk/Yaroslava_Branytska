import csv

def analyze_marketing_metrics(file_path):
    """
    Analyzes user acquisition efficiency (LTV:CAC ratio) and assigns 
    a behavioral churn risk score based on product engagement.
    """
    results = []
    segment_summary = {}

    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            user_id = row['user_id']
            segment = row['segment']
            channel = row['acquisition_channel']
            cac = float(row['cac_usd'])
            mrr = float(row['monthly_revenue_usd'])
            months = int(row['months_active'])
            alerts = int(row['alerts_triggered'])
            inactive_days = int(row['days_since_last_login'])

            # 1. Calculate realized Lifetime Value (LTV) & LTV:CAC Ratio
            ltv = round(mrr * months, 2)
            ltv_cac_ratio = round(ltv / cac, 2) if cac > 0 else 0

            # 2. Risk Management: Behavioral Churn Scoring Model
            if inactive_days > 20 or alerts <= 1:
                churn_risk = "HIGH (Trigger Retention Offer)"
            elif inactive_days > 10:
                churn_risk = "MEDIUM (Send Compliance Digest)"
            else:
                churn_risk = "LOW (Healthy Engagement)"

            results.append({
                'user_id': user_id,
                'segment': segment,
                'ltv': ltv,
                'ltv_cac': ltv_cac_ratio,
                'churn_risk': churn_risk
            })

            # Aggregate metrics by user segment
            if segment not in segment_summary:
                segment_summary[segment] = {'total_ltv': 0, 'total_cac': 0, 'count': 0}
            segment_summary[segment]['total_ltv'] += ltv
            segment_summary[segment]['total_cac'] += cac
            segment_summary[segment]['count'] += 1

    return results, segment_summary


def print_report(results, segment_summary):
    print("=== USER UNIT ECONOMICS & CHURN RISK REPORT ===\n")
    print(f"{'ID':<6} | {'Segment':<18} | {'LTV ($)':<8} | {'LTV:CAC':<8} | {'Churn Risk Status'}")
    print("-" * 78)
    
    for r in results:
        print(f"{r['user_id']:<6} | {r['segment']:<18} | {r['ltv']:<8} | {r['ltv_cac']:<8} | {r['churn_risk']}")

    print("\n=== SEGMENT PROFITABILITY SUMMARY ===\n")
    for seg, data in segment_summary.items():
        avg_ltv = round(data['total_ltv'] / data['count'], 2)
        avg_cac = round(data['total_cac'] / data['count'], 2)
        seg_ratio = round(avg_ltv / avg_cac, 2)
        status = "PROFITABLE" if seg_ratio >= 3.0 else "NEEDS OPTIMIZATION"
        print(f"Segment: {seg:<18} | Avg LTV: ${avg_ltv:<6} | Avg CAC: ${avg_cac:<6} | LTV:CAC: {seg_ratio}x [{status}]")


if __name__ == "__main__":
    user_results, summary = analyze_marketing_metrics('users_data.csv')
    print_report(user_results, summary)
