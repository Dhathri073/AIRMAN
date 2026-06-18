import React from 'react'
import { useAuditLogs } from '../hooks/useAuditLogs'

export default function AuditLogs(){
  const { data, isLoading, error } = useAuditLogs()
  if(isLoading) return <div>Loading audit logs...</div>
  if(error) return <div>Unable to load audit logs.</div>
  return (
    <div>
      <h2>Audit Logs</h2>
      <table className="table">
        <thead>
          <tr>
            <th>Time</th>
            <th>Actor</th>
            <th>Action</th>
            <th>Entity</th>
            <th>Entity ID</th>
            <th>Change</th>
          </tr>
        </thead>
        <tbody>
          {(data||[]).map((log:any)=>(
            <tr key={log.id}>
              <td>{new Date(log.created_at).toLocaleString()}</td>
              <td>{log.actor_id}</td>
              <td>{log.action}</td>
              <td>{log.entity_type}</td>
              <td>{log.entity_id}</td>
              <td>{log.old_value} → {log.new_value}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
