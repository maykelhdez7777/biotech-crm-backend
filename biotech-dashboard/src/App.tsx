// src/App.js
import React, { useEffect, useState } from "react";
import axios from "axios";
import "./App.css"; // Import your CSS file here

const API_BASE = "http://localhost:8000";

interface Account {
  id: string;
  name: string;
  country?: string | null;
  website?: string | null;
}

interface Biospecimen {
  id: string;
  lot_number: string;
  disease_state?: string | null;
  product_type?: string | null;
  volume_ml: number;
  status?: string | null;
}

function App() {
  const [accounts, setAccounts] = useState<Account[]>([]);
  const [biospecimens, setBiospecimens] = useState<Biospecimen[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchAll = async () => {
      try {
        const [accRes, bioRes] = await Promise.all([
          axios.get(`${API_BASE}/accounts/`),
          axios.get(`${API_BASE}/biospecimens/`),
        ]);
        setAccounts(accRes.data);
        setBiospecimens(bioRes.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchAll();
  }, []);

  if (loading) return <div style={{ padding: 20 }}>Loading...</div>;

  return (
    <div style={{ padding: 20, fontFamily: "system-ui" }}>
      <h1>Biotech CRM Dashboard</h1>

      <section style={{ marginTop: 30 }}>
        <h2>Accounts</h2>
        <table>
          <thead>
            <tr>
              <th>Name</th>
              <th>Country</th>
              <th>Website</th>
            </tr>
          </thead>
          <tbody>
            {accounts.map((a) => (
              <tr key={a.id}>
                <td>{a.name}</td>
                <td>{a.country}</td>
                <td>
                  {a.website && (
                    <a href={a.website} target="_blank" rel="noreferrer">
                      {a.website}
                    </a>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      <section style={{ marginTop: 30 }}>
        <h2>Biospecimen Inventory</h2>
        <table>
          <thead>
            <tr>
              <th>Lot</th>
              <th>Disease State</th>
              <th>Type</th>
              <th>Volume (mL)</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {biospecimens.map((b) => (
              <tr key={b.id}>
                <td>{b.lot_number}</td>
                <td>{b.disease_state}</td>
                <td>{b.product_type}</td>
                <td>{b.volume_ml}</td>
                <td>{b.status}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  );
}

export default App;

