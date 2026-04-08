import React from 'react'
import ReactDOM from 'react-dom/client'
import 'bootstrap/dist/css/bootstrap.min.css'
import './styles.css'
import { SearchPage } from './pages/SearchPage'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <SearchPage />
  </React.StrictMode>,
)
