import React from 'react'; import ReactDOM from 'react-dom/client'; import App from './App'; import './styles.css';
declare global { interface Window { Telegram?: { WebApp?: { ready:()=>void; expand:()=>void; initData:string; setHeaderColor?:(c:string)=>void; setBackgroundColor?:(c:string)=>void } } } }
window.Telegram?.WebApp?.ready(); window.Telegram?.WebApp?.expand(); window.Telegram?.WebApp?.setHeaderColor?.('#090e1b'); window.Telegram?.WebApp?.setBackgroundColor?.('#090e1b');
ReactDOM.createRoot(document.getElementById('root')!).render(<React.StrictMode><App/></React.StrictMode>);
