import { api, authHeaders } from './client'

export function fetchDefects(){
  return api.get('/defects', { headers: authHeaders() }).then(r=>r.data)
}

export function fetchDefect(id:number){
  return api.get(`/defects/${id}`, { headers: authHeaders() }).then(r=>r.data)
}

export function createDefect(payload:any){
  return api.post('/defects', payload, { headers: authHeaders() }).then(r=>r.data)
}

export function resolveDefect(id:number){
  return api.patch(`/defects/${id}/resolve`, null, { headers: authHeaders() }).then(r=>r.data)
}
