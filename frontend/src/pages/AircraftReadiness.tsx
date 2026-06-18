import React, { useState } from 'react'
import { useAircraft, useGround, useReady } from '../hooks/useAircraft'
import { useDefects, useCreateDefect, useResolveDefect } from '../hooks/useDefects'
import RoleGuard from '../components/RoleGuard'
import { useToast } from '../components/ToastProvider'

export default function AircraftReadiness(){
  const { data: aircraft, isLoading: aLoading } = useAircraft()
  const { data: defects, isLoading: dLoading } = useDefects()
  const ground = useGround()
  const ready = useReady()
  const createDefect = useCreateDefect()
  const resolveDefect = useResolveDefect()
  const toast = useToast()
  const [payload, setPayload] = useState({aircraft_id:0,description:'',severity:'LOW'})

  if(aLoading || dLoading) return <div>Loading...</div>

  function report(){
    createDefect.mutate(payload, { onSuccess: ()=>toast.push('Defect reported') })
  }

  return (
    <div>
      <h2>Aircraft Readiness</h2>
      <table className="table">
        <thead><tr><th>Reg</th><th>Type</th><th>Status</th><th>TBO</th><th>Defects</th><th>Actions</th></tr></thead>
        <tbody>
          {(aircraft||[]).map((ac:any)=>(
            <tr key={ac.id}>
              <td>{ac.registration}</td>
              <td>{ac.aircraft_type}</td>
              <td>{ac.status}</td>
              <td>{ac.tbo_remaining_hours}</td>
              <td>{(defects||[]).filter((d:any)=>d.aircraft_id===ac.id).length}</td>
              <td>
                <RoleGuard allowed={["MAINTENANCE_OFFICER","ADMIN"]}><button className="button" onClick={()=>ground.mutate(ac.id,{onSuccess:()=>toast.push('Grounded')})}>Ground</button></RoleGuard>
                <RoleGuard allowed={["MAINTENANCE_OFFICER","ADMIN"]}><button className="button" onClick={()=>ready.mutate(ac.id,{onSuccess:()=>toast.push('Marked Ready')})}>Ready</button></RoleGuard>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      <h3 style={{marginTop:16}}>Report Defect</h3>
      <div style={{maxWidth:480}}>
        <div><label>Aircraft ID <input type="number" value={payload.aircraft_id||''} onChange={e=>setPayload({...payload,aircraft_id: Number(e.target.value)})} /></label></div>
        <div><label>Severity <select value={payload.severity} onChange={e=>setPayload({...payload,severity:e.target.value})}><option>LOW</option><option>MEDIUM</option><option>HIGH</option><option>CRITICAL</option></select></label></div>
        <div><label>Description <textarea value={payload.description} onChange={e=>setPayload({...payload,description:e.target.value})} /></label></div>
        <div><button className="button" onClick={report}>Report</button></div>
      </div>

      <h3 style={{marginTop:16}}>Open Defects</h3>
      <table className="table">
        <thead><tr><th>ID</th><th>Aircraft</th><th>Severity</th><th>Description</th><th>Status</th><th>Action</th></tr></thead>
        <tbody>
          {(defects||[]).map((d:any)=>(
            <tr key={d.id}>
              <td>{d.id}</td>
              <td>{d.aircraft_id}</td>
              <td>{d.severity}</td>
              <td>{d.description}</td>
              <td>{d.status}</td>
              <td><RoleGuard allowed={["MAINTENANCE_OFFICER","ADMIN"]}><button className="button" onClick={()=>resolveDefect.mutate(d.id,{onSuccess:()=>toast.push('Resolved')})}>Resolve</button></RoleGuard></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
