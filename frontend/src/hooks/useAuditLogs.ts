import { useQuery } from '@tanstack/react-query'
import { fetchAuditLogs } from '../api/auditLogs'

export function useAuditLogs(){
  return useQuery({ queryKey: ['auditLogs'], queryFn: fetchAuditLogs })
}
