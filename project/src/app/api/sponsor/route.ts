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
      observacoes,
      areaAtuacao,
      valorInvestir
    } = body;

    //Aqui é a logica que calcula a prioridade do patrocinador
    let score = 0;

    if (websiteEmpresa && websiteEmpresa.trim() !== "") score += 1;

    if (Array.isArray(objetivos)) {
      score += objetivos.length;
    }

    if (observacoes && observacoes.trim().length > 20) score += 1;

    if (areaAtuacao === "Materias") {
      score += 4;
    } else if (areaAtuacao === "Microcontroladores") {
      score += 3;
    } else if (areaAtuacao === "Componentes eletronicos") {
      score += 2;
    } else if (areaAtuacao === "Outra") {
      score += 1;
    }

    if (valorInvestir === "Mais de 3000") {
      score += 3;
    } else if (valorInvestir === "1000 a 3000") {
      score += 2;
    } else if (valorInvestir === "Ate 1000") {
      score += 1;
    }

    let prioridadePatrocinador = "Baixa";
    if (score >= 13) {
      prioridadePatrocinador = "Maxima";
    } else if (score >= 10) {
      prioridadePatrocinador = "Alta";
    } else if (score >= 6) {
      prioridadePatrocinador = "Normal";
    }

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

    dadosFormulario.append('entry.239388856', areaAtuacao || '');
    dadosFormulario.append('entry.912311608', valorInvestir || '');

    dadosFormulario.append('entry.1159954651', prioridadePatrocinador);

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