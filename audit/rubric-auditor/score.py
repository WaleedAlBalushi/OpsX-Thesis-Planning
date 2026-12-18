"""Validate and total a linear weighted rubric ledger (Python 3 stdlib only)."""
import argparse
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path


def dec(x):
    if isinstance(x, bool):
        raise ValueError('Boolean is not a score')
    try:
        d = Decimal(str(x))
    except InvalidOperation as e:
        raise ValueError(f'Invalid number: {x}') from e
    if not d.is_finite():
        raise ValueError('Nonfinite score')
    return d


def nonempty(x):
    return isinstance(x, str) and bool(x.strip())


def check_deduction(deduction, seen):
    did = deduction['id']
    if not nonempty(did) or did in seen:
        raise ValueError(f'Duplicate or empty deduction: {did}')
    seen.add(did)
    amount = dec(deduction['amount'])
    if amount < 0 or not all(nonempty(deduction.get(k)) for k in ('reason', 'evidence', 'rule')):
        raise ValueError(f'Invalid or ungrounded deduction: {did}')
    return amount


def calculate(data):
    rows = data['criteria']
    if not isinstance(rows, list) or not rows:
        raise ValueError('Empty criteria')
    expected_ids = data['expected_ids']
    expected_maximum = dec(data['expected_maximum'])
    if not isinstance(expected_ids, list) or not all(nonempty(i) for i in expected_ids) or len(expected_ids) != len(set(expected_ids)):
        raise ValueError('Invalid expected criterion IDs')
    if expected_maximum <= 0:
        raise ValueError('Invalid expected maximum')
    seen, dseen = set(), set()
    output = []
    total = maximum = Decimal(0)
    for row in rows:
        cid = row['id']
        if not nonempty(cid) or cid in seen:
            raise ValueError(f'Duplicate or empty criterion {cid}')
        seen.add(cid)
        cap, base, weight = map(dec, (row['raw_max'], row['base_raw'], row['weight']))
        if cap <= 0 or weight <= 0 or not 0 <= base <= cap:
            raise ValueError(f'Invalid bounds: {cid}')
        deductions = row['deductions']
        if not isinstance(deductions, list):
            raise ValueError(f'Deductions must be a list: {cid}')
        loss = sum((check_deduction(d, dseen) for d in deductions), Decimal(0))
        final = max(Decimal(0), base-loss)
        points = final*weight
        maxpoints = cap*weight
        total += points
        maximum += maxpoints
        output.append(dict(id=cid, raw_final=str(final), raw_deductions=str(loss), weighted=str(points), maximum=str(maxpoints), lost=str(maxpoints-points)))
    if set(expected_ids) != seen:
        raise ValueError('Criterion coverage mismatch')
    if expected_maximum != maximum:
        raise ValueError('Maximum mismatch')
    overall = data.get('overall_deductions', [])
    if not isinstance(overall, list):
        raise ValueError('Overall deductions must be a list')
    global_loss = Decimal(0)
    global_rows = []
    for deduction in overall:
        amount = check_deduction(deduction, dseen)
        unit = deduction['unit']
        if unit == 'weighted_points':
            points = amount
        elif unit in ('percent_of_maximum', 'percent_of_subtotal'):
            if amount > 100:
                raise ValueError('Percentage deduction exceeds 100')
            points = amount * (maximum if unit == 'percent_of_maximum' else total) / 100
        else:
            raise ValueError(f'Unknown overall deduction unit: {unit}')
        global_loss += points
        global_rows.append(dict(id=deduction['id'], unit=unit, amount=str(amount), weighted_loss=str(points)))
    final = max(Decimal(0), total-global_loss)
    return dict(criteria=output, subtotal=str(total), overall_deductions=global_rows,
                overall_weighted_loss=str(total-final), total=str(final), maximum=str(maximum),
                lost=str(maximum-final), percentage=str(final*100/maximum))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('ledger',type=Path)
    args=p.parse_args()
    try:
        print(json.dumps(calculate(json.loads(args.ledger.read_text(encoding='utf-8-sig'))),indent=2))
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as e:
        p.exit(2, f'Invalid ledger: {e}\n')


if __name__ == '__main__':
    main()
