import React from 'react'
import { Link } from 'react-router-dom'
import { useSorties, useRelease, useAirborne, useLanded, useClose } from '../hooks/useSorties'
import RoleGuard from '../components/RoleGuard'
import { useToast } from '../components/ToastProvider'

export default function SortieBoard(){
  const { data, isLoading } = useSorties()
  const release = useRelease()
  const airborne = useAirborne()
  const landed = useLanded()
  const close = useClose()
  const toast = useToast()
  if(isLoading) return <div>Loading...</div>
  const rows = data || []
  return (
    <div>
      <h2>Sortie Board</h2>
      <table className="table">
        <thead><tr><th>Sortie</th><th>Cadet</th><th>Instructor</th><th>Aircraft</th><th>Status</th><th>Actions</th></tr></thead>
        <tbody>
          {rows.map((s:any)=>(
            <tr key={s.id}>
              <td><Link to={`/sorties/${s.id}`}>{s.sortie_number}</Link></td>
              <td>{s.cadet_id}</td>
              <td>{s.instructor_id}</td>
              <td>{s.aircraft_id}</td>
              <td>{s.status}</td>
              <td>
                <RoleGuard allowed={["DISPATCHER","ADMIN"]}><button className="button" onClick={()=>release.mutate(s.id,{onSuccess:()=>toast.push('Released')})} disabled={release.isLoading}>Release</button></RoleGuard>
                <RoleGuard allowed={["INSTRUCTOR","DISPATCHER","ADMIN"]}><button className="button" onClick={()=>airborne.mutate(s.id,{onSuccess:()=>toast.push('Marked airborne')})} disabled={airborne.isLoading}>Airborne</button></RoleGuard>
                <RoleGuard allowed={["INSTRUCTOR","DISPATCHER","ADMIN"]}><button className="button" onClick={()=>landed.mutate(s.id,{onSuccess:()=>toast.push('Marked landed')})} disabled={landed.isLoading}>Landed</button></RoleGuard>
                <RoleGuard allowed={["DISPATCHER","ADMIN"]}><button className="button" onClick={()=>close.mutate(s.id,{onSuccess:()=>toast.push('Closed')})} disabled={close.isLoading}>Close</button></RoleGuard>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
