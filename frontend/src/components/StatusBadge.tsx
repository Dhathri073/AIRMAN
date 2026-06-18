import React from 'react'

export default function StatusBadge({status}:{status:string}){
  const color = status.includes('READY')? 'green' : status.includes('AIRBORNE')? 'orange' : status.includes('GROUND')? 'red' : 'gray'
  const style = {padding:'4px 8px', borderRadius:6, background: color === 'green' ? '#10B981' : color === 'red' ? '#EF4444' : color === 'orange' ? '#F59E0B' : '#6B7280', color:'#fff'}
  return <span style={style}>{status}</span>
}
