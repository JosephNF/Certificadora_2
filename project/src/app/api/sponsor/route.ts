import { NextResponse } from 'next/server';

export async function POST(request: Request) {
  try {
    const body = await request.json();
    
    const { 
      companyName, 
      contactName, 
      email, 
      phone, 
      websiteEmpresa, 
      objetivos,
      observacoes 
    } = body;

    const GOOGLE_FORMS_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfBIoP8cKpnRGfOW4qyE6as2rchWBcm8oFlqa4AFpuYnFBphw/formResponse";

    const dadosFormulario = new URLSearchParams();

    dadosFormulario.append('entry.973672901', companyName || '');
    dadosFormulario.append('entry.726635645', contactName || '');
    dadosFormulario.append('entry.478688842', email || '');
    dadosFormulario.append('entry.54989978', phone || '');
    dadosFormulario.append('entry.1547800673', websiteEmpresa || '');

    if (Array.isArray(objetivos)) {
      objetivos.forEach((objetivo: string) => {
        dadosFormulario.append('entry.203358428', objetivo);
      });
    }

    dadosFormulario.append('entry.1953972763', observacoes || '');

    console.log("Dados formatados sendo enviados ao Google:", dadosFormulario.toString());

    // Modificado: Tiramos o mode: 'no-cors' e adicionamos .toString() no body
    const googleResponse = await fetch(GOOGLE_FORMS_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      },
      body: dadosFormulario.toString() 
    });

    // O Google Forms costuma retornar status 200 mesmo quando processa o envio do formResponse
    if (!googleResponse.ok) {
      console.error("Resposta negativa do Google Forms:", googleResponse.status);
    }

    return NextResponse.json({ 
      success: true, 
      message: "Patrocinador enviado e registrado na planilha do Google!" 
    }, { status: 201 });

  } catch (error) {
    console.error("Erro na rota de criação:", error);
    return NextResponse.json({ success: false, error: "Erro interno ao processar a criação" }, { status: 500 });
  }
}