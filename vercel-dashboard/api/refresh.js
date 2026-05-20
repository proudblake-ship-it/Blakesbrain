// Cron endpoint — called daily by Vercel to warm the cache
// Also used later for Telegram/email notifications
export default async function handler(req, res) {
  // Verify cron secret to prevent public abuse
  if (req.headers["authorization"] !== `Bearer ${process.env.CRON_SECRET}`) {
    return res.status(401).json({ error: "Unauthorized" });
  }

  try {
    // Warm the data cache
    const base = process.env.VERCEL_URL
      ? `https://${process.env.VERCEL_URL}`
      : "http://localhost:3000";

    const dataRes = await fetch(`${base}/api/data`, { cache: "no-store" });
    const data = await dataRes.json();

    const activeDeals = (data.deals || []).filter(
      d => d.properties.hs_deal_stage_probability > 0 &&
           d.properties.hs_deal_stage_probability < 1
    );

    const pipelineValue = activeDeals.reduce(
      (s, d) => s + parseFloat(d.properties.amount || 0), 0
    );

    // TODO: Send Telegram/email notification here once connected
    // payload = { pipelineValue, dealCount: activeDeals.length, refreshedAt: data.refreshedAt }

    res.status(200).json({
      ok: true,
      refreshedAt: data.refreshedAt,
      activeDeals: activeDeals.length,
      pipelineValue,
    });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
}
