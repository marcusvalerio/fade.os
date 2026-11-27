import { cn } from "@/lib/cn";
import { CortexMark } from "@/components/ui/cortex-mark";
import { Wordmark } from "@/components/ui/wordmark";
import {
  IconeInicio,
  IconeAgenda,
  IconeAtendimento,
  IconeVenda,
  IconeCaixa,
  IconeRecibo,
  IconeFinanceiro,
  IconeComissoes,
  IconeClientes,
  IconeServicos,
  IconeProdutos,
  IconeEstoque,
  IconeEquipe,
  IconeConfiguracoes,
  IconeAjuda,
  IconeSino,
} from "@/components/ui/nav-icons";

/**
 * Molduras do produto na landing.
 *
 * `ProductWindow` é o chrome real do CORTEX depois do redesenho
 * (components/app-nav.tsx): a sidebar recolhida, com os itens nos grupos
 * Dia a dia, Dinheiro e Cadastros separados por um fio, o item ativo com
 * fundo discreto, ícone em azul e o quadrado da marca; no rodapé,
 * Configurações, Ajuda, o sino e a conta. No computador NADA fica acima do
 * conteúdo — a página começa no próprio título. No celular, a faixa fina
 * com menu, marca, barbearia e sino.
 *
 * Tudo aqui é ilustração: `inert` tira a moldura da ordem de tabulação e da
 * árvore de acessibilidade, e a `figcaption` descreve a tela.
 */

export type AreaProduto = "inicio" | "agenda" | "atendimento" | "caixa" | "financeiro" | "clientes" | "equipe";

type Icone = (p: { className?: string }) => React.ReactElement;

const GRUPOS: { area?: AreaProduto; Icone: Icone }[][] = [
  [
    { area: "inicio", Icone: IconeInicio },
    { area: "agenda", Icone: IconeAgenda },
    { area: "atendimento", Icone: IconeAtendimento },
    { Icone: IconeVenda },
  ],
  [
    { area: "caixa", Icone: IconeCaixa },
    { Icone: IconeRecibo },
    { area: "financeiro", Icone: IconeFinanceiro },
    { Icone: IconeComissoes },
  ],
  [
    { area: "clientes", Icone: IconeClientes },
    { Icone: IconeServicos },
    { Icone: IconeProdutos },
    { Icone: IconeEstoque },
    { area: "equipe", Icone: IconeEquipe },
  ],
];

export function ProductWindow({
  area,
  descricao,
  children,
  className,
  corpoClassName,
}: {
  area: AreaProduto;
  /** O que a tela mostra, em uma frase — lida só por leitor de tela. */
  descricao: string;
  children: React.ReactNode;
  className?: string;
  corpoClassName?: string;
}) {
  return (
    <figure className={cn("light m-0", className)}>
      <figcaption className="sr-only">{descricao}</figcaption>
      <div className="lp-window" inert>
        <div className="lp-window-rail">
          <span className="mb-2 mt-0.5 flex h-5 items-center">
            <CortexMark size={11} />
          </span>
          {GRUPOS.map((grupo, g) => (
            <span key={g} className="flex flex-col items-center gap-px">
              {g > 0 && <span aria-hidden className="lp-window-rail-fio" />}
              {grupo.map(({ area: a, Icone }, i) => (
                <span key={i} className="lp-window-rail-item" data-active={a && a === area ? "" : undefined}>
                  <Icone className="size-3.5" />
                </span>
              ))}
            </span>
          ))}
          <span className="mt-auto flex flex-col items-center gap-px pt-2 border-t border-shell-border">
            <span className="lp-window-rail-item"><IconeConfiguracoes className="size-3.5" /></span>
            <span className="lp-window-rail-item"><IconeAjuda className="size-3.5" /></span>
            <span className="lp-window-rail-item relative">
              <IconeSino className="size-3.5" />
            </span>
            <span className="mt-1 size-6 rounded-xs grid place-items-center bg-surface-muted text-[0.5625rem] font-semibold text-shell-foreground">
              MA
            </span>
          </span>
        </div>
        <div className="lp-window-header">
          <span className="flex items-center gap-2.5 min-w-0">
            <span aria-hidden className="flex flex-col gap-0.75">
              <span className="block h-px w-3.5 bg-current" />
              <span className="block h-px w-3.5 bg-current" />
              <span className="block h-px w-2.5 bg-current" />
            </span>
            <Wordmark tamanho="sm" />
          </span>
          <span className="flex items-center gap-2.5 min-w-0">
            <span className="truncate text-caption text-shell-muted">Sua Barbearia</span>
            <IconeSino className="size-4 shrink-0" />
          </span>
        </div>
        <div className={cn("lp-window-body", corpoClassName)}>{children}</div>
      </div>
    </figure>
  );
}

/** A faixa fina do topo do app no celular: menu, marca, barbearia e sino. */
export function TopoCelular({ empresa = "Sua Barbearia" }: { empresa?: string }) {
  return (
    <div className="flex items-center gap-2.5 h-14 px-4 bg-shell-bg text-shell-foreground">
      <span aria-hidden className="flex flex-col gap-1">
        <span className="block h-px w-4.5 bg-current" />
        <span className="block h-px w-4.5 bg-current" />
        <span className="block h-px w-3 bg-current" />
      </span>
      <Wordmark tamanho="sm" />
      <span className="ml-auto min-w-0 truncate text-caption text-shell-muted">{empresa}</span>
      <IconeSino className="size-5 shrink-0" />
    </div>
  );
}

const ABAS_BARBEIRO: { rotulo: string; Icone: Icone }[] = [
  { rotulo: "Agenda", Icone: IconeAgenda },
  { rotulo: "Atender", Icone: IconeAtendimento },
  { rotulo: "Clientes", Icone: IconeClientes },
  { rotulo: "Comissões", Icone: IconeComissoes },
];

/** A barra de abas fixa embaixo, como o barbeiro vê (app-nav.tsx, AbasDoCelular). */
export function AbasCelular({ ativa }: { ativa: "Agenda" | "Atender" | "Clientes" | "Comissões" }) {
  const item = "flex min-h-16 flex-col items-center justify-center gap-1 text-caption";
  return (
    <div className="absolute inset-x-0 bottom-0 z-[2] grid grid-cols-5 border-t border-border bg-surface/95 backdrop-blur">
      {ABAS_BARBEIRO.map(({ rotulo, Icone }) => (
        <span key={rotulo} className={cn(item, rotulo === ativa ? "font-bold text-info-ink" : "text-muted")}>
          <Icone className="size-5.5" />
          {rotulo}
        </span>
      ))}
      <span className={cn(item, "text-muted")}>
        <svg viewBox="0 0 24 24" className="size-5.5" fill="currentColor" aria-hidden>
          <circle cx="5" cy="12" r="1.8" />
          <circle cx="12" cy="12" r="1.8" />
          <circle cx="19" cy="12" r="1.8" />
        </svg>
        Mais
      </span>
    </div>
  );
}

/**
 * Celular em CSS puro. O conteúdo é diagramado a 375px — a largura em que
 * o CORTEX é validado no celular — e reduzido com `zoom`, para a tela do
 * aparelho mostrar exatamente a composição real do produto, não uma versão
 * espremida dela.
 */
export function PhoneFrame({
  tamanho = "md",
  descricao,
  children,
  className,
  statusEscura = false,
}: {
  tamanho?: "sm" | "md" | "lg";
  descricao: string;
  children: React.ReactNode;
  className?: string;
  /** Barra de status sobre fundo escuro (ex.: header do app). */
  statusEscura?: boolean;
}) {
  return (
    <figure className={cn("light m-0", className)}>
      <figcaption className="sr-only">{descricao}</figcaption>
      <div className={cn("lp-phone", `lp-phone-${tamanho}`)} inert>
        <span className="lp-phone-island" aria-hidden />
        <div className="lp-phone-screen">
          <div
            className="lp-phone-status"
            style={statusEscura ? { background: "var(--shell-bg)" } : undefined}
            aria-hidden
          />
          <div className="lp-phone-content">{children}</div>
        </div>
      </div>
    </figure>
  );
}
