import sys, json
T = "72a3b2fa-20d9-40cd-8899-23d2bcb757aa"
def v(name, lit=None):
    return lit if lit is not None else "{{$var:%s.%s}}" % (T, name)
def sql(f=None, l=None, u=None, tv=None, m=None, b=None, test=False):
    q = lambda x: ("'%s'" % x) if test else x
    return f"""WITH n AS (SELECT
 COALESCE(NULLIF(regexp_replace(COALESCE({q(v('fiber_mb', f))}::text,''), '[^0-9]', '', 'g'), '')::int, 0) AS fiber,
 COALESCE(NULLIF(regexp_replace(COALESCE({q(v('mobile_lines', l))}::text,''), '[^0-9]', '', 'g'), '')::int, 0) AS need_lines,
 lower(COALESCE({q(v('unlimited_data', u))}::text, '')) IN ('true','yes','1') AS unl,
 lower(COALESCE({q(v('tv', tv))}::text, '')) IN ('true','yes','1') AS tv,
 lower(COALESCE({q(v('wifi_mesh', m))}::text, '')) IN ('true','yes','1') AS mesh,
 NULLIF(regexp_replace(COALESCE({q(v('budget', b))}::text,''), '[^0-9.]', '', 'g'), '')::numeric AS budget),
pol AS (SELECT max_pct, string_to_array(replace(steps_pct, ' ', ''), ',')::int[] AS steps FROM discount_policy WHERE id = 1),
ef AS (SELECT max(monthly_fee) FILTER (WHERE extra_id = 'LINE_30') AS l30, max(monthly_fee) FILTER (WHERE extra_id = 'LINE_UNL') AS lunl,
       max(monthly_fee) FILTER (WHERE extra_id = 'TV_PACK') AS tvf, max(monthly_fee) FILTER (WHERE extra_id = 'MESH') AS meshf FROM extras),
cov AS (SELECT c.plan_id, c.fiber_mb, c.lines AS plines, c.setup_fee, a.x30, b.xunl, n.*,
   c.monthly_fee + a.x30 * ef.l30 + b.xunl * ef.lunl + CASE WHEN n.tv THEN ef.tvf ELSE 0 END + CASE WHEN n.mesh THEN ef.meshf ELSE 0 END AS list_fee
 FROM catalog c CROSS JOIN n CROSS JOIN ef CROSS JOIN (VALUES (0), (1)) a(x30) CROSS JOIN (VALUES (0), (1)) b(xunl)
 WHERE (CASE WHEN n.fiber = 0 THEN c.fiber_mb = 0 ELSE c.fiber_mb >= n.fiber END)
   AND c.lines + a.x30 + b.xunl >= n.need_lines
   AND (a.x30 + b.xunl = 0 OR c.lines + a.x30 + b.xunl = n.need_lines)
   AND (b.xunl = 0 OR n.unl)
   AND (NOT n.unl OR (CASE WHEN c.mobile_gb_per_line >= 999 THEN c.lines ELSE 0 END) + b.xunl >= n.need_lines)
   AND c.lines <= GREATEST(n.need_lines, (SELECT min(c2.lines) FROM catalog c2 WHERE c2.fiber_mb = c.fiber_mb))),
lean AS (SELECT * FROM cov WHERE fiber_mb = (SELECT min(fiber_mb) FROM cov)),
priced AS (SELECT l.*, d AS discount_pct, round(l.list_fee * (100 - d) / 100, 2) AS final_monthly_fee
 FROM lean l CROSS JOIN pol CROSS JOIN unnest(ARRAY[0] || pol.steps) AS d WHERE d <= pol.max_pct)
SELECT plan_id,
 concat_ws(',', CASE WHEN x30 = 1 THEN 'LINE_30' END, CASE WHEN xunl = 1 THEN 'LINE_UNL' END, CASE WHEN tv THEN 'TV_PACK' END, CASE WHEN mesh THEN 'MESH' END) AS extra_ids,
 discount_pct, list_fee, final_monthly_fee, setup_fee,
 (budget IS NULL OR final_monthly_fee <= budget) AS fits_budget,
 (discount_pct > 0) AS requires_12_month_commitment
FROM priced
ORDER BY (budget IS NULL OR final_monthly_fee <= budget) DESC,
 CASE WHEN budget IS NULL OR final_monthly_fee <= budget THEN discount_pct ELSE -discount_pct END,
 CASE WHEN budget IS NULL OR final_monthly_fee <= budget THEN -final_monthly_fee ELSE final_monthly_fee END
LIMIT 1"""
if __name__ == "__main__":
    cases = [("G-10", "300", "2", "false", "true", "false", ""), ("G-04", "300", "4", "true", "false", "false", "84"), ("P-011", "300", "1", "false", "false", "false", "38"), ("H-02", "600", "3", "false", "false", "false", "60"),
             ("H-07", "1000", "2", "true", "false", "false", "68"), ("B-03", "600", "2", "false", "false", "false", "44"),
             ("P-004", "0", "1", "false", "false", "false", "18"), ("H-01", "1000", "1", "false", "false", "true", "80")]
    parts = [f"SELECT '{c[0]}' AS buyer, * FROM ({sql(*c[1:], test=True)}) s{i}" for i, c in enumerate(cases)]
    print(" UNION ALL ".join(parts))
