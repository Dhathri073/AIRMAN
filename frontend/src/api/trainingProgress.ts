import { api, authHeaders } from './client'

export function createTraining(payload:any){
  return api.post('/training-progress', payload, { headers: authHeaders() }).then(r=>r.data)
}

export function fetchTrainingBySortie(sortieId:number){
  return api.get(`/training-progress/${sortieId}`, { headers: authHeaders() }).then(r=>r.data)
}

export function submitTraining(id:number){
  return api.patch(`/training-progress/${id}/submit`, null, { headers: authHeaders() }).then(r=>r.data)
}

export function approveTraining(id:number){
  return api.patch(`/training-progress/${id}/approve`, null, { headers: authHeaders() }).then(r=>r.data)
}

export function rejectTraining(id:number){
  return api.patch(`/training-progress/${id}/reject`, null, { headers: authHeaders() }).then(r=>r.data)
}
