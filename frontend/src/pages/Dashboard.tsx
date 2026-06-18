import React from 'react'
import { useSorties } from '../hooks/useSorties'

export default function Dashboard(){
  const { data, isLoading } = useSorties()
  if(isLoading) return <div>Loading...</div>
  const sorties = data || []
  const today = sorties.length
  return (
    <div>
      <h2>Operations Dashboard</h2>
      <div>Sorties total: {today}</div>
    </div>
  )
}
