try { if (localStorage.getItem('fond') === 'blanc') document.documentElement.classList.add('blanc') } catch { /* fond noir par défaut */ }
import '@fontsource-variable/rethink-sans'
import '@fontsource-variable/rethink-sans/wght-italic.css'
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
