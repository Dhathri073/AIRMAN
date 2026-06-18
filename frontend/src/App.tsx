import React from 'react'
import { Routes, Route, Link } from 'react-router-dom'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import SortieBoard from './pages/SortieBoard'
import SortieDetail from './pages/SortieDetail'
import TrainingProgress from './pages/TrainingProgress'
import AircraftReadiness from './pages/AircraftReadiness'
import AuditLogs from './pages/AuditLogs'

export default function App(){
  return (
    <div className="app-container">
      <nav className="nav">
        <Link to="/">Dashboard</Link> | <Link to="/sorties">Sortie Board</Link> | <Link to="/aircraft">Aircraft</Link> | <Link to="/audit-logs">Audit</Link>
      </nav>
      <main>
        <Routes>
          <Route path="/login" element={<Login/>} />
          <Route path="/" element={<Dashboard/>} />
          <Route path="/sorties" element={<SortieBoard/>} />
          <Route path="/sorties/:id" element={<SortieDetail/>} />
          <Route path="/training/:id" element={<TrainingProgress/>} />
          <Route path="/aircraft" element={<AircraftReadiness/>} />
          <Route path="/audit-logs" element={<AuditLogs/>} />
        </Routes>
      </main>
    </div>
  )
}
