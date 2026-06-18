import React from 'react'
import { Link, useParams } from 'react-router-dom'
import { useAuditLogs } from '../hooks/useAuditLogs'
import { useSorties } from '../hooks/useSorties'
import { useTrainingBySortie } from '../hooks/useTraining'

export default function SortieDetail(){
  const { id } = useParams()
  const sortieId = Number(id)
  const { data: audits } = useAuditLogs()
  const { data: sorties, isLoading: sortiesLoading } = useSorties()
  const { data: training, isLoading: trainingLoading } = useTrainingBySortie(sortieId)
  const sortie = (sorties||[]).find((s:any)=>String(s.id) === String(sortieId))
  const timeline = (audits||[]).filter((a:any)=>a.entity_type==='sortie' && String(a.entity_id)===String(sortieId))
  return (
    <div>
      <h2>Sortie Detail {id}</h2>
      <Link to={`/training/${id}`}>View / Create Training Progress</Link>
      {sortiesLoading ? <div>Loading sortie...</div> : sortie ? (
        <div>
          <div>Sortie #: {sortie.sortie_number}</div>
          <div>Cadet: {sortie.cadet_id} Instructor: {sortie.instructor_id}</div>
          <div>Aircraft: {sortie.aircraft_id}</div>
          <div>Status: {sortie.status}</div>
          <h3>Training Progress</h3>
          {trainingLoading ? <div>Loading training...</div> : (
            <div>
              {(training||[]).length === 0 ? <div>No training progress records found for this sortie.</div> : (
                <table className="table">
                  <thead>
                    <tr><th>ID</th><th>Status</th><th>Cadet</th><th>Instructor</th><th>Remarks</th></tr>
                  </thead>
                  <tbody>
                    {(training||[]).map((tp:any)=>(
                      <tr key={tp.id}>
                        <td>{tp.id}</td>
                        <td>{tp.status}</td>
                        <td>{tp.cadet_id}</td>
                        <td>{tp.instructor_id}</td>
                        <td>{tp.remarks}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </div>
          )}
          <h3>Timeline</h3>
          <ul>
            {timeline.map((t:any)=>(<li key={t.id}>{new Date(t.created_at).toLocaleString()} — {t.action} ({t.old_value} → {t.new_value})</li>))}
          </ul>
        </div>
      ) : <div>Sortie not found</div>}
    </div>
  )
}
