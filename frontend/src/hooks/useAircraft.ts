import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { fetchAircraft, groundAircraft, readyAircraft } from '../api/aircraft'

export function useAircraft(){
  return useQuery({ queryKey: ['aircraft'], queryFn: fetchAircraft })
}

export function useGround(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>groundAircraft(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['aircraft'] }) })
}

export function useReady(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>readyAircraft(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['aircraft'] }) })
}
