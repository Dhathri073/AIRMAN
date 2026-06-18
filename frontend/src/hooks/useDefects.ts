import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { fetchDefects, createDefect, resolveDefect } from '../api/defects'

export function useDefects(){
  return useQuery({ queryKey: ['defects'], queryFn: fetchDefects })
}

export function useCreateDefect(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (p:any)=>createDefect(p), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['defects','aircraft'] }) })
}

export function useResolveDefect(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>resolveDefect(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['defects','aircraft'] }) })
}
