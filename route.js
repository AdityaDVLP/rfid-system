import { NextResponse } from 'next/server'
import { supabase } from '@/lib/supabase'

export async function GET() {
  const { data } = await supabase
    .from('rfid_logs')
    .select('*')
    .order('timestamp', { ascending: false })
    .limit(20)

  return NextResponse.json(data)
}
