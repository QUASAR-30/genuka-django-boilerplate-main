import React, { useEffect } from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';
import api from '../api/client';

const Login: React.FC = () => {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const code = searchParams.get('code');

  const GENUKA_CLIENT_ID = import.meta.env.VITE_GENUKA_CLIENT_ID || "019aeb8b-cfbe-72a3-bb28-b54c537d7d4a";
  const REDIRECT_URI = "http://localhost:5173"; // Assuming vite default port
  const AUTH_URL = `https://staging.genuka.com/oauth/authorize?response_type=code&client_id=${GENUKA_CLIENT_ID}&redirect_uri=${REDIRECT_URI}&scope=company.read orders.read customers.read`;

  useEffect(() => {
    if (code) {
      handleLogin(code);
    }
  }, [code]);

  const handleLogin = async (authCode: string) => {
    try {
      const response = await api.post('/oauth/token', { code: authCode });
      const { access_token, company } = response.data;

      localStorage.setItem('token', access_token);
      localStorage.setItem('company', JSON.stringify(company));

      navigate('/dashboard');
    } catch (error) {
      console.error("Login failed", error);
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100vh', fontFamily: 'Arial, sans-serif' }}>
      <h1>SmartKYC</h1>
      <p>Le Badge de Confiance du B2B Africain</p>

      {!code && (
        <a href={AUTH_URL} style={{ padding: '10px 20px', backgroundColor: '#007bff', color: 'white', textDecoration: 'none', borderRadius: '5px', fontWeight: 'bold' }}>
          Se connecter avec Genuka
        </a>
      )}
      {code && <p>Authentification en cours...</p>}
    </div>
  );
};

export default Login;
