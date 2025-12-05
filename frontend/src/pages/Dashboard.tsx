import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api/client';

interface TrustScoreData {
  score: number;
  metrics: {
    total_revenue: number;
    average_basket: number;
    order_count: number;
    customer_count: number;
  };
}

const Dashboard: React.FC = () => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(true);
  const [data, setData] = useState<TrustScoreData | null>(null);
  const [company, setCompany] = useState<any>(null);

  useEffect(() => {
    const token = localStorage.getItem('token');
    const companyStr = localStorage.getItem('company');

    if (!token) {
      navigate('/');
      return;
    }

    if (companyStr) {
      setCompany(JSON.parse(companyStr));
    }

    fetchTrustScore(token);
  }, []);

  const fetchTrustScore = async (token: string) => {
    try {
      const response = await api.post('/trustscores/calculate', { token });
      setData(response.data);
    } catch (error) {
      console.error("Failed to fetch score", error);
      // Handle error (e.g., token expired)
    } finally {
      setLoading(false);
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('company');
    navigate('/');
  };

  if (loading) return <div style={{ padding: '20px' }}>Chargement...</div>;

  return (
    <div style={{ fontFamily: 'Arial, sans-serif', maxWidth: '800px', margin: '0 auto', padding: '20px' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '40px' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
            {company?.logo_url && <img src={company.logo_url} alt="Logo" style={{ width: '50px', height: '50px', borderRadius: '50%' }} />}
            <h2>{company?.name || 'Tableau de bord'}</h2>
        </div>
        <button onClick={logout} style={{ padding: '8px 16px', cursor: 'pointer' }}>Déconnexion</button>
      </div>

      <div style={{ backgroundColor: '#f8f9fa', padding: '30px', borderRadius: '10px', textAlign: 'center', marginBottom: '30px' }}>
        <h3>TrustScore</h3>
        <div style={{ fontSize: '64px', fontWeight: 'bold', color: data?.score && data.score > 700 ? 'green' : data?.score && data.score > 400 ? 'orange' : 'red' }}>
            {data?.score} <span style={{ fontSize: '24px', color: '#666' }}>/ 1000</span>
        </div>
        <p>Badge de confiance vérifiable</p>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
        <div style={{ padding: '20px', border: '1px solid #eee', borderRadius: '8px' }}>
            <h4>Commandes</h4>
            <p style={{ fontSize: '24px', fontWeight: 'bold' }}>{data?.metrics.order_count}</p>
        </div>
        <div style={{ padding: '20px', border: '1px solid #eee', borderRadius: '8px' }}>
            <h4>Revenus Totaux</h4>
            <p style={{ fontSize: '24px', fontWeight: 'bold' }}>{data?.metrics.total_revenue.toLocaleString()} FCFA</p>
        </div>
        <div style={{ padding: '20px', border: '1px solid #eee', borderRadius: '8px' }}>
            <h4>Clients</h4>
            <p style={{ fontSize: '24px', fontWeight: 'bold' }}>{data?.metrics.customer_count}</p>
        </div>
        <div style={{ padding: '20px', border: '1px solid #eee', borderRadius: '8px' }}>
            <h4>Panier Moyen</h4>
            <p style={{ fontSize: '24px', fontWeight: 'bold' }}>{data?.metrics.average_basket.toLocaleString()} FCFA</p>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
