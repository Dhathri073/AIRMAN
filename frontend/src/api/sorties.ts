import { api, authHeaders } from './client'

export function fetchSorties(){
  return api.get('/sorties', { headers: authHeaders() }).then(r=>r.data)
}

export function releaseSortie(id:number){
  return api.patch(`/sorties/${id}/release`, null, { headers: authHeaders() }).then(r=>r.data)
}

export function markAirborne(id:number){
  return api.patch(`/sorties/${id}/airborne`, null, { headers: authHeaders() }).then(r=>r.data)
}

export function markLanded(id:number){
  return api.patch(`/sorties/${id}/landed`, null, { headers: authHeaders() }).then(r=>r.data)
}

export function closeSortie(id:number){
  return api.patch(`/sorties/${id}/close`, null, { headers: authHeaders() }).then(r=>r.data)
}
