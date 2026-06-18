import { api, authHeaders } from './client'

export function fetchAircraft(){
  return api.get('/aircraft', { headers: authHeaders() }).then(r=>r.data)
}

export function groundAircraft(id:number){
  return api.patch(`/aircraft/${id}/ground`, null, { headers: authHeaders() }).then(r=>r.data)
}

export function readyAircraft(id:number){
  return api.patch(`/aircraft/${id}/ready`, null, { headers: authHeaders() }).then(r=>r.data)
}
