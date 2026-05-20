const HUBSPOT_TOKEN = process.env.HUBSPOT_ACCESS_TOKEN;
const BASE = "https://api.hubapi.com";

async function fetchHS(path, body) {
  const res = await fetch(`${BASE}${path}`, {
    method: body ? "POST" : "GET",
    headers: {
      Authorization: `Bearer ${HUBSPOT_TOKEN}`,
      "Content-Type": "application/json",
    },
    ...(body && { body: JSON.stringify(body) }),
  });
  if (!res.ok) throw new Error(`HubSpot ${res.status}: ${await res.text()}`);
  return res.json();
}

async function getDeals() {
  const data = await fetchHS("/crm/v3/objects/deals/search", {
    filterGroups: [],
    properties: ["dealname","amount","dealstage","closedate","pipeline","hs_deal_stage_probability","hs_lastmodifieddate","hubspot_owner_id"],
    sorts: [{ propertyName: "hs_lastmodifieddate", direction: "DESCENDING" }],
    limit: 100,
  });
  return data.results || [];
}

async function getContacts() {
  const data = await fetchHS(
    "/crm/v3/objects/contacts?limit=20&properties=firstname,lastname,company,lifecyclestage,email&sort=-lastmodifieddate"
  );
  return data.results || [];
}

async function getTotals() {
  const [deals, contacts] = await Promise.all([
    fetchHS("/crm/v3/objects/deals/search", { filterGroups: [], limit: 1 }),
    fetchHS("/crm/v3/objects/contacts/search", { filterGroups: [], limit: 1 }),
  ]);
  return { totalDeals: deals.total || 0, totalContacts: contacts.total || 0 };
}

export default async function handler(req, res) {
  if (!HUBSPOT_TOKEN) {
    return res.status(500).json({ error: "HUBSPOT_ACCESS_TOKEN not set" });
  }

  try {
    const [deals, contacts, totals] = await Promise.all([
      getDeals(),
      getContacts(),
      getTotals(),
    ]);

    res.setHeader("Cache-Control", "s-maxage=3600, stale-while-revalidate=86400");
    res.status(200).json({
      deals,
      contacts,
      totalDeals: totals.totalDeals,
      totalContacts: totals.totalContacts,
      refreshedAt: new Date().toISOString(),
    });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
}
