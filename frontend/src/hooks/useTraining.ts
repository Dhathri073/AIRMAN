import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { createTraining, fetchTrainingBySortie, submitTraining, approveTraining, rejectTraining } from '../api/trainingProgress'

export function useCreateTraining(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (p:any)=>createTraining(p), onSuccess: (data, variables:any) => qc.invalidateQueries({ queryKey: ['training', variables.sortie_id] }) })
}

export function useTrainingBySortie(sortieId?: number){
  return useQuery({ queryKey: ['training', sortieId], queryFn: () => fetchTrainingBySortie(sortieId ?? 0), enabled: !!sortieId })
}

export function useSubmitTraining(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>submitTraining(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['training'] }) })
}

export function useApproveTraining(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>approveTraining(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['training'] }) })
}

export function useRejectTraining(){
  const qc = useQueryClient()
  return useMutation({ mutationFn: (id:number)=>rejectTraining(id), onSuccess: ()=>qc.invalidateQueries({ queryKey: ['training'] }) })
}
