import { api, authHeaders } from './client'

export function fetchAuditLogs(){
  return api.get('/audit-logs', { headers: authHeaders() }).then(r=>r.data)
}
