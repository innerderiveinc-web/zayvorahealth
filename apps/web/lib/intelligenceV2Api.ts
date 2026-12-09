/**
 * ZAYVORA HEALTH OS 2.0 — Clinical Intelligence API Client
 * Fetches versioned Organ-Axis models, Mizaj temperaments, and Evidence levels via Gateway.
 */

const API_BASE_URL =
  process.env.NEXT_PUBLIC_GATEWAY_URL ||
  process.env.NEXT_PUBLIC_KNOWLEDGE_API_URL ||
  "http://localhost:8000";

export interface OrganAxisItem {
  code: string;
  name: string;
  translation: string;
}

export interface OrganAxisVersionsResponse {
  canonical_version: string;
  models: Record<
    string,
    {
      axis_count: number;
      status: string;
      source: string;
      axes: OrganAxisItem[];
    }
  >;
}

export interface MizajTemperamentItem {
  temperament: string;
  translation: string;
  quality: string;
}

export async function fetchOrganAxisVersions(): Promise<OrganAxisVersionsResponse> {
  const res = await fetch(`${API_BASE_URL}/api/v1/organ-axes/versions`);
  if (!res.ok) {
    throw new Error(`Failed to fetch Organ-Axis versions (${res.status})`);
  }
  return res.json() as Promise<OrganAxisVersionsResponse>;
}

export async function fetchMizajTemperaments(): Promise<MizajTemperamentItem[]> {
  const res = await fetch(`${API_BASE_URL}/api/v1/mizaj-temperaments`);
  if (!res.ok) {
    throw new Error(`Failed to fetch Mizaj temperaments (${res.status})`);
  }
  return res.json() as Promise<MizajTemperamentItem[]>;
}
