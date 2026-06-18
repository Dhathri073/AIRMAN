import React, { useState } from 'react'
import { useParams } from 'react-router-dom'
import { useCreateTraining, useTrainingBySortie, useSubmitTraining, useApproveTraining } from '../hooks/useTraining'
import RoleGuard from '../components/RoleGuard'
import { useToast } from '../components/ToastProvider'

export default function TrainingProgress(){
  const { id } = useParams()
  const sortieId = Number(id)
  const create = useCreateTraining()
  const submit = useSubmitTraining()
  const approve = useApproveTraining()
  const { data: training, isLoading: trainingLoading, error } = useTrainingBySortie(sortieId)
  const toast = useToast()
  const [form, setForm] = useState({maneuver_score:4,communication_score:4,situational_awareness_score:4,remarks:''})

  function doCreate(){
    const payload = { sortie_id: sortieId, cadet_id: 0, instructor_id: 0, lesson_type: 'TBD', ...form }
    create.mutate(payload, {onSuccess:()=>toast.push('Training saved')})
  }

  function doSubmit(tpId:number){
    submit.mutate(tpId, {onSuccess:()=>toast.push('Submitted')})
  }

  function doApprove(tpId:number){
    approve.mutate(tpId, {onSuccess:()=>toast.push('Approved')})
  }

  return (
    <div>
      <h2>Training Progress for Sortie {id}</h2>
      {trainingLoading ? (
        <div>Loading training records...</div>
      ) : error ? (
        <div>Unable to load training records.</div>
      ) : (
        <div>
          <h3>Existing Records</h3>
          {(training || []).length === 0 ? (
            <div>No training progress exists yet.</div>
          ) : (
            <table className="table">
              <thead>
                <tr><th>ID</th><th>Status</th><th>Cadet</th><th>Instructor</th><th>Remarks</th><th>Actions</th></tr>
              </thead>
              <tbody>
                {(training || []).map((tp:any)=>(
                  <tr key={tp.id}>
                    <td>{tp.id}</td>
                    <td>{tp.status}</td>
                    <td>{tp.cadet_id}</td>
                    <td>{tp.instructor_id}</td>
                    <td>{tp.remarks}</td>
                    <td>
                      <RoleGuard allowed={["INSTRUCTOR","ADMIN"]}>
                        <button className="button" onClick={()=>doSubmit(tp.id)} disabled={submit.isLoading}>Submit</button>
                      </RoleGuard>
                      <RoleGuard allowed={["CFI","ADMIN"]}>
                        <button className="button" onClick={()=>doApprove(tp.id)} disabled={approve.isLoading} style={{marginLeft:8}}>Approve</button>
                      </RoleGuard>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      )}

      <div style={{maxWidth:480, marginTop:24}}>
        <h3>New Training Progress</h3>
        <div>
          <label>Remarks<br/><textarea value={form.remarks} onChange={e=>setForm({...form,remarks:e.target.value})} /></label>
        </div>
        <div>
          <label>Maneuver <input type="number" min={1} max={5} value={form.maneuver_score} onChange={e=>setForm({...form,maneuver_score:Number(e.target.value)})} /></label>
        </div>
        <div>
          <label>Communication <input type="number" min={1} max={5} value={form.communication_score} onChange={e=>setForm({...form,communication_score: Number(e.target.value)})} /></label>
        </div>
        <div>
          <label>Situational Awareness <input type="number" min={1} max={5} value={form.situational_awareness_score} onChange={e=>setForm({...form,situational_awareness_score: Number(e.target.value)})} /></label>
        </div>
        <div style={{marginTop:12}}>
          <button className="button" onClick={doCreate} disabled={create.isLoading}>Save Training Progress</button>
        </div>
      </div>
    </div>
  )
}
