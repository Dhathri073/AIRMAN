import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { fetchSorties, releaseSortie, markAirborne, markLanded, closeSortie } from '../api/sorties'

export function useSorties(){
  return useQuery({ queryKey: ['sorties'], queryFn: fetchSorties })
}

export function useRelease(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>releaseSortie(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['sorties'] }) })
}

export function useAirborne(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>markAirborne(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['sorties'] }) })
}

export function useLanded(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>markLanded(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['sorties'] }) })
}

export function useClose(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>closeSortie(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['sorties'] }) })
}
