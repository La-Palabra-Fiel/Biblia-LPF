# Flujo de trabajo

El nombre público actual es **LPF**. `Biblia-LBF`, los esquemas `lbf-*`, las
extensiones `.lbf.*` y las rutas `bibles/LBF/` se conservan como identificadores
técnicos históricos.

Lea el juramento en `README.md` antes de escribir español.
Lea también `SOURCE_POLICY.md`. Su lista de fuentes es cerrada: si el paquete
no basta, el versículo queda en `HOLD`. El modelo no busca otra fuente. Una
persona solo puede investigar ese `HOLD` mediante las excepciones humanas
cerradas que `SOURCE_POLICY.md` enumere expresamente.

La traducción es el procedimiento de abajo. El detalle de archivos y
comandos está en `tools/pipeline/README.md`. `STATUS.md` y
`tools/verify.py` no aceptan un versículo.

## Traducir

Un capítulo a la vez. Un versículo, un paquete de fuente. No empezar
por el español ya escrito. Numeración protestante. NT: TR1894. AT:
OSHB/WLC. Español actual de Latinoamérica (`tú` / ustedes). Nombres:
`translation/PROPER_NAMES.md`.

El modelo no navega, no recupera documentos y no recibe otra Biblia. La LPF
existente no entra al prompt de redacción. Toda unidad del candidato cita
`sourceTokenIds`; una cuestión que el paquete no resuelve se aparta para una
persona.

El nombre divino es una forma fijada y comprobada mecánicamente: todo יהוה
explícito se traduce **Yahvé**. Nunca se usa Jehová, Yavé, Yahweh, Yahveh,
YHWH ni SEÑOR como sustituto de יהוה. Esto no altera el tratamiento distinto
de אדני como **Adonai** cuando funciona como apelativo fijado.

Como norma editorial de la LPF, se escriben con mayúscula los pronombres y
formas posesivas cuyo referente es inequívocamente Dios, Jesús o el
Espíritu Santo: **Él, Tú, Ti, Te, Lo, Le, Se, Su, Sus, Suyo** y sus formas
flexionadas. Esta mayúscula reverencial no añade significado ni resuelve un
referente ambiguo. Los pronombres referidos a seres humanos permanecen en
minúscula.

### Política nominal: Jesús y Cristo

Por adjudicación editorial humana del 9 de noviembre de 2026, la LPF conserva
**Jesús** y **Cristo** como dos palabras españolas distintas y mantiene el
orden de los dos tokens griegos:

- `Ἰησοῦς Χριστός` y sus formas flexionadas → **Jesús, *el* Cristo**, con las
  adaptaciones de caso y sintaxis que exija la oración;
- `Χριστός Ἰησοῦς` y sus formas flexionadas → **Cristo Jesús**.

No se usa **Jesucristo**, porque fusiona dos tokens, ni **Jesús Cristo**, porque
no es español natural. El artículo **el** de **Jesús, *el* Cristo** es una
palabra suplida y siempre lleva cursiva. En la alineación, **Jesús** se enlaza
con el token de `Ἰησοῦς` y ***el* Cristo** con el token de `Χριστός`; la coma
permanece solo en el texto español y nunca entra en la superficie de la unidad.
No se invierte el orden para imitar otra edición griega.

Esta decisión se aplica a candidatos nuevos y revisiones humanas solicitadas.
No autoriza una sustitución masiva, no reabre aprobaciones y no altera por sí
sola los borradores históricos del NT.

La decisión de significado sigue esta evidencia, en este orden de trabajo:

```text
forma → morfología → sintaxis → discurso → uso en el corpus original
```

Los léxicos y la investigación Paleo-Hebrew son testigos secundarios. Pueden
describir opciones o señalar un problema, pero no eligen el sentido del
contexto. Una afirmación que la evidencia canónica no justifica queda en
`HOLD`.

### Política léxica: נְחֹשֶׁת, bronce

Por decisión editorial humana del 4 de noviembre de 2026, נְחֹשֶׁת
(H5178; lema aumentado `5178 a`) se traduce de manera consistente como
**bronce**, con las adaptaciones gramaticales necesarias, por ejemplo
**de bronce**. No se alterna con **cobre** por preferencia del modelo.
Esta adjudicación fija la denominación española; no afirma una composición
química exacta ni incorpora fuentes externas al paquete autorizado.
Se aplica a las nuevas propuestas y a las revisiones humanas solicitadas;
no reabre aprobaciones ni autoriza una sustitución masiva del texto existente.

### Política léxica: תּוֹלַעַת שָׁנִי, gusano de escarlata

Por instrucción humana del 4 de noviembre de 2026, la expresión
תּוֹלַעַת שָׁנִי se traduce consistentemente como **gusano de escarlata**,
conservando tanto תּוֹלַעַת (H8438; lema aumentado `8438 b`) como
שָׁנִי (H8144) y su relación de constructo. Queda retirada la propuesta de
reducir este compuesto a **escarlata**. La fluidez o una preferencia editorial
no autorizan omitir la referencia explícita al gusano.

Esta regla preserva el contenido de la superficie; no identifica una especie,
un procedimiento de teñido ni una técnica textil. No fija por sí sola el
sentido de las apariciones independientes de ninguno de los dos términos,
ni sustituye la jerarquía de evidencia del paquete de cada versículo.
**Gusano de escarlata** no lleva cursivas: traduce palabras presentes en la
fuente. En la alineación, **gusano** y **de escarlata** se enlazan con sus
respectivos tokens; una conjunción unida al primer token se conserva con él.

Se aplica a las nuevas propuestas y a las revisiones solicitadas. No autoriza
sustituciones masivas, cambios automáticos de aprobaciones ni modificaciones
de los artefactos históricos para simular una adjudicación humana en la app.

### Política léxica: las doce piedras del pectoral

Por adjudicación editorial humana del 4 de noviembre de 2026, la LBF usa las
siguientes denominaciones convencionales para las doce piedras de Éxodo
28:17–20, sus repeticiones en Éxodo 39:10–13 y las menciones inequívocas de
esas mismas piedras dentro del contexto de las vestiduras sacerdotales:

| Posición | Lema hebreo | Denominación LBF |
| --- | --- | --- |
| 1 | אֹדֶם (H124) | **cornalina** |
| 2 | פִּטְדָה (H6357) | **topacio** |
| 3 | בָּרֶקֶת (H1304) | **esmeralda** |
| 4 | נֹפֶךְ (H5306) | **carbunclo** |
| 5 | סַפִּיר (H5601) | **zafiro** |
| 6 | יַהֲלֹם (H3095) | **diamante** |
| 7 | לֶשֶׁם (H3958) | **rubí** |
| 8 | שְׁבוֹ (H7618) | **ágata** |
| 9 | אַחְלָמָה (H306) | **amatista** |
| 10 | תַּרְשִׁישׁ (H8658) | **jaspe amarillo** |
| 11 | שֹׁהַם (H7718) | **ónice** |
| 12 | יָשְׁפֵה (H3471) | **jaspe** |

Estas formas conservan doce designaciones españolas distintas y fijan la
terminología del proyecto; no afirman una identificación mineralógica
concluyente. **Diamante** en esta lista es la denominación editorial de
יַהֲלֹם, no una deducción de otra traducción ni una equiparación con
שָׁמִיר. En Jeremías 17:1, donde שָׁמִיר describe la punta dura que
graba, la adjudicación contextual es **pedernal**. Esa decisión no fija las
apariciones de שָׁמִיר que designen espinos ni autoriza trasladar **pedernal**
a otro lema.

La alineación enlaza cada denominación con su propio token; cuando una
conjunción está unida a la piedra en hebreo, permanece en la misma unidad
española, por ejemplo **y diamante**. Esta adjudicación se aplica a propuestas
nuevas y revisiones humanas solicitadas. No reabre aprobaciones ni autoriza
sustituciones masivas o alteraciones de artefactos históricos.

### Política léxica: arrepentimiento, pesar y cambio de rumbo

Por adjudicación editorial humana del 11 de noviembre de 2026, el texto bíblico
de la LPF no usa ninguna forma española de la familia **arrepent-**. Quedan
prohibidas, entre otras, **arrepentirse**, **arrepentir**, **arrepentimiento**,
**arrepentido** y todas sus formas conjugadas o flexionadas. La prohibición es
editorial y global: esas palabras han acumulado sentidos incompatibles y pueden
ocultar distinciones que el original conserva entre reconsiderar, sentir pesar,
cambiar de conducta, volver, desistir, compadecerse y consolar.

La documentación puede mencionar esas formas para explicar la prohibición,
pero nunca aparecen en la traducción canónica ni en superficies de alineación.
Cada aparición expresa con palabras más precisas lo que sostengan su forma,
morfología, sintaxis y contexto. La semejanza etimológica, la tradición de una
versión o la primera definición de un léxico no decide el sentido.

En el NT deben conservarse distintas estas familias:

- `μετανοέω` / `μετάνοια` expresan un cambio de mente, juicio o manera de
  pensar. La redacción parte de **cambiar de manera de pensar**, **cambiar de
  parecer** o **cambio de mente**, según la sintaxis y el contexto. No se les
  añade pesar emocional si el contexto no lo expresa. Esta familia no
  significa por sí sola **dejar de pecar**, **abandonar los pecados**,
  **reformar la conducta** ni **hacer penitencia**; tampoco convierte esas
  acciones en una condición de salvación. Cuando el contexto identifica
  aquello acerca de lo cual se cambia de juicio —una afirmación, una persona,
  una promesa, un objeto de confianza o cualquier otro referente—, la
  traducción conserva esa relación exacta. Si no lo identifica explícitamente,
  no se inventa. Las obras posteriores pueden ser presentadas por el pasaje
  como resultado o evidencia del cambio, pero nunca se introducen dentro del
  significado del lema.
- `μεταμέλομαι` expresa una preocupación o pesar posterior, que según el
  contexto puede acompañar una reconsideración. La redacción parte de
  **sentir pesar** o **lamentar** cuando el pesar es el foco; **cambiar de
  parecer** exige que la construcción y el resultado lo sostengan;
  **retractarse** se reserva para una declaración, promesa o juramento cuya
  revocación esté en primer plano. No se
  confunde automáticamente con la familia `μετανοέω` / `μετάνοια` y tampoco
  se traduce con una forma española prohibida de la familia **arrepent-**.

En `HEB.7.21`, la cita de `PSA.110.4` une `οὐ μεταμεληθήσεται` con el
juramento de Yahvé y con el sacerdocio «para siempre». La adjudicación para la
revisión futura de ese versículo es **no se retractará**. Esta redacción
expresa que el juramento no será revocado; no convierte `μεταμέλομαι` en
sinónimo de `μετανοέω` / `μετάνοια` ni afirma que el foco sea un pesar
emocional. La adjudicación no modifica automáticamente el texto existente ni
autoriza una sustitución masiva en otras apariciones del lema.

En el AT tampoco se impone una sola palabra española:

- `נחם` (H5162) se decide por tronco, construcción, participantes y contexto.
  Puede comunicar consuelo, pesar, compasión, reconsideración o desistimiento;
  ninguna forma española de la familia **arrepent-** está permitida.
- `שוב` (H7725) comunica volver o cambiar de dirección, física o
  figuradamente. No se le añade por sí solo pesar emocional ni un cambio de
  mente.

Estas descripciones son política editorial, no evidencia suficiente para un
versículo. En cada aparición manda la cadena canónica completa. Si dos de
estas familias aparecen juntas, el español debe mantener su contraste. Si el
contexto no permite escoger entre dos realizaciones españolas, el resultado es
`HOLD`.

Especialmente en pasajes acerca de la salvación, la traducción no puede
convertir una interpretación soteriológica en significado léxico. Debe mostrar
qué relación expresa realmente el griego —por ejemplo, el contenido juzgado,
la orientación indicada, la confianza nombrada o la fe coordinada— y guardar
silencio donde el texto guarde silencio.

### Política léxica: convertirse, conversión, giro y regreso

**Convertirse** y **conversión** son opciones contextuales permitidas, no glosas
automáticas ni sinónimos de **creer/fe**. Cuando una construcción expresa una
transformación con resultado explícito, **convertir(se) en** conserva su uso
normal. Cuando H7725, G1994, G1995, G4762 o G654 expresan giro, regreso,
orientación, atención o apartamiento, el español se elige por la construcción.

La reorientación religiosa real puede expresarse con **convertirse/conversión**
si el lector la entiende correctamente. Se prefiere **volver**, **volverse** o
**regresar** cuando **convertirse** sugeriría falsamente que Israel u otra
persona cambia de una religión a otra en vez de regresar a una relación ya
existente. Los complementos expresos —por ejemplo, de los ídolos, a Dios o al
Señor— deben conservarse.

Cuando `πιστεύω/πίστις` y `ἐπιστρέφω` aparecen juntos, cada familia conserva su
propia traducción y alineación. La decisión, sus controles documentales y la
opción aprobada para Hechos 15:3 están documentados en
[`notes/research/conversion.md`](notes/research/conversion.md).

### Política léxica: Seol, Hades, Gehena y Tártaro

Por adjudicación editorial humana del 12 de noviembre de 2026, **infierno** no
se usa como traducción alineada de H7585 `שְׁאוֹל`, G86 `ᾅδης`, G1067
`γέεννα` ni G5020 `ταρταρόω`. La palabra puede aparecer en documentación o
notas explicativas, pero no reemplaza esas superficies en el texto bíblico.

- H7585 se traduce **Seol**.
- G86 se traduce **Hades**. La relación intertextual con Seol puede explicarse,
  pero no borra las dos formas fuente. En particular, no se identifica Hades
  con el lago de fuego que lo recibe en Apocalipsis 20:14.
- G1067 se traduce **Gehena**, con una sola *n* conforme a la forma española
  reconocida. Sus complementos expresos, como **de fuego**, se conservan.
- G5020 se realiza como verbo con **Tártaro**, por ejemplo **arrojar al
  Tártaro** o **confinar en el Tártaro**, según la construcción. No se trata
  como otro sustantivo de lugar.

La investigación canónica, literaria, documental, latina y española está en
[`notes/research/infierno.md`](notes/research/infierno.md). Esta política se
aplica a propuestas nuevas y a revisiones humanas abiertas; no autoriza una
sustitución masiva ni conserva `done` después de cambiar texto o alineación.

### Política léxica: alma, vida y persona

Por adjudicación editorial humana del 12 de noviembre de 2026, H5315
`נֶפֶשׁ` y G5590 `ψυχή` no reciben una glosa española automática. **Alma**
permanece permitida, pero la construcción, los participantes y el discurso
deben seleccionar entre estas realizaciones:

- **alma** cuando el texto contrasta la persona interior con cuerpo o espíritu,
  o conserva una identidad personal que **vida** o **persona** borrarían;
- **vida** cuando se mata, salva, arriesga, entrega, pone, pierde o recupera;
- **persona** o **individuo** cuando seres humanos son contados, identificados
  como grupo o tratados como personas completas;
- **ser viviente** o **criatura viviente** cuando la expresión designa al ser
  completo, incluidos animales;
- **ánimo**, **ser**, **yo**, **deseo** u otra realización solo cuando la
  construcción específica y el español natural la sostengan.

La traducción no añade inmortalidad, separabilidad ni una oposición entre
cuerpo y alma donde el texto no la exprese. Tampoco fusiona H5315 con H5397
`נְשָׁמָה` o H7307 `רוּחַ`, ni G5590 con G4151 `πνεῦμα` o G2222 `ζωή`.
Que la realización española sea **vida** no cambia el token fuente ni permite
alinearla como si fuera `ζωή`.

La investigación canónica, documental, literaria, latina y española está en
[`notes/research/alma.md`](notes/research/alma.md). La política se aplica a
propuestas nuevas y revisiones humanas abiertas; no autoriza sustituciones
masivas ni conserva `done` después de cambiar texto o alineación.

Para una cuestión léxica griega que permanezca en `HOLD`, una persona puede
consultar el corpus documental DDbDP bajo la excepción cerrada de
`SOURCE_POLICY.md`. Debe citar el documento, conservar su datación y marcar
letras restituidas o inciertas. El corpus no se entrega al modelo, una
frecuencia no decide el sentido y la conclusión humana debe quedar registrada
en el expediente o la adjudicación correspondiente. `duke-nlp` solo descubre
candidatos; nunca aporta la evidencia final.

La consulta nunca es silenciosa. Antes de abrir o buscar DDbDP se anuncia
**«Consultando DDbDP»** con la cuestión concreta. Al terminar se registra en
`source/greek/documentary-koine/CONSULTATIONS.json`; el resumen entregado al
usuario cita su `consultationId` e indica expresamente si el modelo recibió o
no la evidencia. Consultar de nuevo un inventario existente cita su entrada
original; ampliar la pregunta crea una entrada nueva.

Filón, Josefo, Plutarco, Dión Crisóstomo y Epicteto/Arriano pueden consultarse
bajo la excepción literaria cerrada de `SOURCE_POLICY.md`. Antes de la
consulta se anuncia cuál se abre y qué familia se investiga; después se
registra la consulta en
`source/greek/literary-koine/CONSULTATIONS.json`. Solo se usan sus ediciones
griegas fijadas. Las traducciones paralelas y las anotaciones automáticas se
excluyen.

Los registros se mantienen separados: DDbDP representa documentos; Filón,
prosa filosófica y exegética; Josefo, prosa histórica y apologética; y los
tres controles grecorromanos, biografía, oratoria o filosofía de finales del
siglo I y comienzos del II. No se suman frecuencias entre ellos. No se estudia
una interpretación teológica, pero sí se lee el contexto lingüístico inmediato,
porque una superficie aislada no permite reconocer participantes, objeto,
causa ni resultado. La consulta no entra en el paquete del modelo; solo una
conclusión humana documentada puede resolver el `HOLD` correspondiente.

La Vulgata Clementina fijada puede consultarse bajo la excepción cerrada de
`SOURCE_POLICY.md` únicamente para reconstruir la **recepción latina** de una
familia terminológica. Se anuncia la consulta y se registra en
`source/latin/clementine-vulgate/CONSULTATIONS.json`. Nunca se la presenta como
testigo del uso griego del siglo I, como reconstrucción crítica del primer
texto de Jerónimo ni como autoridad para escoger el español. No entra en el
paquete del modelo y no resuelve un `HOLD` por sí sola.

En Éxodo 13:17, el nifal `יִנָּחֵם`, seguido por ver la guerra y volver a
Egipto, describe reconsiderar el rumbo: **cambie de parecer**, no el genérico
**se arrepienta**. Esta adjudicación no convierte esa traducción en glosa fija
para otras apariciones de `נחם`.

### Política léxica: `מלאך`, mensajero y posible identidad divina

La LBF traduce `מלאך` (H4397) por **mensajero** cuando designa a un enviado,
sin sustituirlo por **ángel** para adelantar una conclusión acerca de la
naturaleza del referente. La misma palabra hebrea recibe la misma base
española en expresiones que el relato puede relacionar entre sí.

La traducción conserva con precisión la determinación y el genitivo:

- `מַלְאַךְ יְהוָה` → **el mensajero de Yahvé**;
- `מַלְאַךְ הָאֱלֹהִים` → **el mensajero de Dios**;
- un `מַלְאָךְ` verdaderamente indefinido → **un mensajero**;
- `מַלְאָכִי` → **Mi mensajero**, con la persona y posesión que exija el
  contexto.

No se armonizan **Yahvé** y **Dios**, y no se cambia **mensajero** por
**ángel** cuando cambia el genitivo. Así quedan visibles tanto la distinción
formal como una posible continuidad narrativa. Si un mismo episodio alterna
**el mensajero de Yahvé** y **el mensajero de Dios**, o pone habla divina en
boca del mensajero, la traducción preserva exactamente esas designaciones,
pronombres y palabras. No añade **Cristo**, **un ángel creado** ni otra
identificación ontológica.

**Mensajero** no se escribe con mayúscula inicial para insinuar una
cristofanía: el hebreo no codifica tal mayúscula, y añadirla resolvería por
tipografía una cuestión que el texto deja a la exégesis. Esta política tampoco
afirma que todas las apariciones de `מלאך` tengan el mismo referente; la
identidad se sigue por la sintaxis y el discurso de cada pasaje.

En Éxodo 14:19, el artículo de `הָאֱלֹהִים` hace definida toda la cadena de
constructo: **el mensajero de Dios**, no **un mensajero de Dios**. La frase
preserva la posibilidad de que el relato lo relacione con **el mensajero de
Yahvé** sin decidir por traducción si se trata de Cristo preencarnado.

Open Scriptures HebrewLexicon es el testigo léxico autorizado para el AT,
fijado por commit y checksum. El paquete llega a él desde el lema Strong
aumentado de OSHB; sus sentidos siguen siendo opciones secundarias y nunca
eligen la traducción. El cargador sigue también las remisiones internas
explícitas de BDB ligadas a una forma morfológica; no puede reducir una forma
remitida a la primera entrada del índice Strong (por ejemplo,
`לְהָטִים` remite a misterio/encantamiento, mientras el singular de Génesis
3:24 permanece llama). TBESG entra al paquete griego únicamente mediante el
cargador de lista positiva fijado por commit y checksum; su cobertura de los
identificadores léxicos Robinson se valida en pruebas. El campo `Meaning` de TBESH está bloqueado
por el aviso de Online Bible; el paquete no lo lee. TFLSJ y TFLSJ extra están
presentes pero no autorizados. HALOT, DCH y BDAG tampoco entran al paquete
automático sin una licencia escrita específica para ese uso.

La sintaxis del AT procede únicamente de la capa estructural permitida de
MACULA Hebrew, fijada y comprobada contra OSHB. El cargador descarta glosas,
traducciones, equivalentes griegos, SDBH, dominios, marcos y sentidos elegidos.
Cada palabra debe coincidir en orden y superficie hebrea con OSHB; una sola
discrepancia produce `HOLD_SOURCE_MISMATCH`. El contexto inmediato se construye
del OSHB y el uso de corpus se recupera localmente del mismo OSHB, priorizando
lema, morfología y relación sintáctica de manera determinista.

La sintaxis del NT se construye como una capa nativa de TR1894. MACULA Greek,
en el commit y bajo la lista positiva fijados por `SOURCE_POLICY.md`, puede
proponer solamente límites, anidamiento, categorías, reglas, funciones,
cabezas y tipos de cláusula. Scrivener TR1894 conserva todos los terminales y
Robinson conserva la morfología de trabajo. Una rama que corresponda de manera
exacta puede proyectarse con su procedencia. Primero se aplican las adaptaciones
estructurales cerradas de `SOURCE_POLICY.md`, incluida la brecha aislada
uno-a-uno `tr-authority-isolated-one-to-one-v1`. Después, toda discrepancia
TR/MACULA que quede recibe `tr-authority-fallback-v1`: se conservan las ramas
exactas, se retiran los terminales MACULA ausentes de Scrivener y los terminales
TR restantes se presentan en orden en una rama nativa sin función sintáctica
inventada. Esta capa transparente no afirma acuerdo textual ni sintáctico.
Un terminal MACULA fuera de los límites SCV se registra y se retira a nivel de
capítulo; nunca se fuerza dentro de un versículo Scrivener.
Un token TR textualmente correspondido cuyo terminal no aparezca en un árbol
MACULA proyectable se registra aparte como estructuralmente no colocado y entra
en el respaldo sin perder su condición de correspondencia textual.
Una reconciliación SCV/Robinson ya aprobada no vuelve a `HOLD` por diferir en
superficie: cuando ocupa una ranura aislada se adapta mediante
`tr-authority-approved-robinson-binding-v1`. Si aparece dentro de una brecha
MACULA mayor, la morfología permanece resuelta y la rama usa el respaldo TR si
ninguna adaptación más específica puede conservarla.
Una omisión MACULA aislada también puede resolverse sin decisión por versículo
cuando al retirar el terminal ausente de TR queda exactamente un solo grupo
válido: `tr-authority-macula-only-promote-child-v1` promueve ese grupo y
registra la reparación. Ninguna rama con múltiples hijos restantes se reduce
automáticamente.
Una transposición se adapta solamente cuando el grupo mínimo es plano y sus
terminales forman exactamente el mismo multiconjunto que TR. La regla
`tr-authority-flat-permutation-v1` reemplaza el grupo entero por terminales
nativos en orden TR; nunca aplana un subgrupo para conseguirlo.
Nunca se importan como autoridad una palabra de Nestle 1904 o SBLGNT, una
glosa, un sentido, un dominio, un marco, un rol semántico ni un referente de
MACULA.

El respaldo TR elimina el `HOLD` causado únicamente por usar MACULA como texto
comparativo. No elimina un `HOLD` real de SCV/Robinson ni obliga al modelo a
traducir una construcción que forma, morfología, contexto y corpus no
resuelvan. La estructura comparativa original permanece visible para auditoría.

En la capa previa de texto y morfología, Scrivener SCV decide la superficie
cuando existe una correspondencia uno-a-uno con un token UTR; Robinson aporta
el análisis, no una lectura sustitutiva. Si cambian la cantidad o el orden de
los tokens, el versículo queda `HOLD` hasta una adjudicación humana específica.

SCV también decide los límites protestantes de versículo. Una secuencia UTR
idéntica que cruce otro límite se redistribuye al límite SCV sin consulta
textual adicional; cada análisis conserva su localizador UTR de procedencia.

La proyección MACULA comienza con `python3 tools/build_nt_macula_mapping.py`.
Solo un token cuya superficie y orden concuerden inequívocamente en SCV,
Robinson y MACULA puede ser anclaje terminal. Una adjudicación SCV/Robinson
con superficies distintas o una unión de tokens sigue disponible para la
morfología, pero queda excluida de la proyección MACULA y produce `HOLD` en la
rama afectada. No se usan anclas de dos fuentes.
`python3 tools/build_nt_macula_candidate.py <libro> <capítulo>` genera material
de revisión en `nt-syntax/candidates/`; nunca lo convierte en sintaxis canónica
ni resuelve automáticamente un `HOLD`.
`python3 tools/build_all_nt_macula_candidates.py` construye la misma capa
derivada para los 260 capítulos protestantes del NT, sin llamadas pagadas y sin
aprobar diferencias. Cada candidato queda ligado solamente a las decisiones
humanas de su propio capítulo; una adjudicación en otro capítulo no lo vuelve
obsoleto.

Team Desk muestra los 260 capítulos en **Estructura griega del NT — cola
completa por capítulo**. Esa vista vuelve a comprobar el manifiesto, el hash del
mapeo, la política de acuerdo triple y la cobertura completa del capítulo.
La vista estructural no escribe una segunda copia de la sintaxis. La fase de
redacción del NT permanece bloqueada mientras falte un candidato o quede un
`HOLD` estructural en cualquier capítulo. Una vez terminada esa fase global,
cada paquete individual todavía debe llegar a `READY_FOR_MODEL` antes de una
llamada de redacción.

Cuando una persona resuelve una rama `HOLD` directamente desde TR1894 y
Robinson, la decisión se registra en
`source/greek/TR1894/MACULA_STRUCTURE_ADJUDICATIONS.json`. El generador
reemplaza solamente la rama nombrada por terminales nativos TR, conserva el
orden TR y propaga la procedencia humana a sus antepasados mínimos. Nunca crea
un enlace MACULA ficticio. Team Desk distingue en azul **TR resuelto**, en
violeta **TR adaptado** por la regla determinista, en verde el acuerdo triple y
en ámbar los `HOLD` todavía abiertos.

La autorización de esta fuente no desbloquea por sí sola el NT. Antes de una
llamada de modelo deben pasar la verificación del commit y los checksums, la
correspondencia completa con los tokens TR1894, las pruebas de rechazo de
campos prohibidos, la validación del árbol TR1894 y las capas requeridas de
contexto, corpus y evidencia léxica. Hasta entonces el paquete del versículo
permanece `HOLD`; esto no bloquea los versículos hermanos que ya estén listos.

El trabajo humano del NT se realiza en una sola sesión por versículo, no en
tres pasadas independientes. Team Desk presenta primero la superficie
Scrivener, la morfología Robinson y la proyección estructural disponible. Si
la rama MACULA está en `HOLD`, la persona la adjudica allí mismo como estructura
nativa TR; el modelo no recibe el versículo antes de esa adjudicación. Cuando
el paquete queda completo, la misma sesión continúa con la redacción española,
los enlaces inversos palabra-a-token TR y la aprobación humana. El español se
enlaza siempre a los tokens TR, nunca directamente a un terminal MACULA. La
decisión estructural queda guardada para el estudio posterior de cláusulas y
no obliga a volver a recorrer el versículo.

### Camino GPT autorizado

Cuando el usuario autoriza explícitamente el camino pagado, GPT-6.2 Sol redacta
un versículo a la vez desde el paquete canónico. Devuelve solamente el español,
las unidades con `sourceTokenIds`, incertidumbres y conceptos añadidos (que
debe dejar vacíos). El lint local comprueba reglas mecánicas. Para contener el
costo, el auditor independiente no se ejecuta rutinariamente: compara el
candidato con el mismo paquete, sin reescribir, solamente cuando el candidato
declara incertidumbre, falla una regla local o la persona solicita la auditoría.

La mesa de equipo fija `reasoning.effort=low` para la redacción de cribado y
limita la salida total a 4.000 tokens por versículo. Después de la comparación
ciega y la revisión humana del 1 de diciembre de 2026, GPT-6.2 Sol queda fijado
para las llamadas nuevas. Los candidatos históricos de `gpt-5.6-sol` y
`gpt-6.1-sol` creados con `low` o `medium` siguen siendo válidos y se reutilizan;
el cambio de modelo o costo nunca obliga a comprarlos otra vez.
La auditoría independiente
de fidelidad es una escalada pagada de un solo versículo, nunca una fase
automática del capítulo. Cada artefacto registra su esfuerzo. La comprobación mecánica del español es
local y determinista; la fluidez final la adjudica la persona que lee el
versículo y después el capítulo completo. No se paga una tercera llamada para
suplantar esa lectura humana. Las decisiones difíciles incluyen como máximo
dos explicaciones breves ligadas a `sourceTokenIds`; no se pide ni se conserva
razonamiento interno del modelo. Las llamadas fijan límites de salida que
incluyen los tokens de razonamiento para contener el costo.

Las adjudicaciones humanas aprobadas forman una memoria visible para los
revisores y deben mantener consistente la política del proyecto. Esa memoria
no entra al prompt como evidencia, no entrega al modelo el español anterior y
nunca puede elegir un sentido contra el paquete canónico. Solo las reglas
generales ya fijadas —por ejemplo, conservar imágenes concretas, usar Yahvé y
no suavizar— son precedentes vinculantes del modelo. Una decisión léxica o
sintáctica anterior puede alertar al revisor, pero el versículo presente debe
quedar justificado otra vez por su propia superficie, gramática y contexto.

La mesa clasifica las nuevas decisiones humanas para que los problemas
repetidos puedan contarse y revisarse. La categoría no convierte una decisión
en evidencia ni en regla del modelo. Una repetición solamente puede llegar a
ser regla general mediante una decisión normativa humana explícita que se
incorpore a este flujo y a las instrucciones correspondientes.

Las reglas normativas de familias léxicas se registran de forma estructurada en
`translation/LEXICAL_POLICY.json`. El paquete selecciona mecánicamente solo las
entradas cuyos Strong o secuencias de Strong aparecen en el versículo. El
traductor recibe opciones españolas, condiciones y restricciones; debe elegir
por superficie, gramática, sintaxis, discurso y corpus, o declarar
incertidumbre. El enlace y resumen del expediente aparecen únicamente en Team
Desk para la revisión humana: la investigación externa no entra al prompt.

La aprobación explícita del capítulo puede aprobar de una vez, bajo el nombre
del revisor, los candidatos preparados que estén exactamente sin cambios y
pasen todos los controles locales: paquete vigente, cobertura y precisión de
unidades, reconstrucción del español y cursivas, lint, y ausencia de
incertidumbres, conceptos añadidos, omisiones o fallos de auditoría. Esta acción
registra una aprobación individual ligada al texto y las unidades exactas de
cada versículo limpio. Todo versículo en `HOLD` queda sin aprobar y debe
adjudicarse por separado. El manifiesto final del capítulo solamente se escribe
cuando ya no queda ningún `HOLD`.

Esa aprobación final del capítulo promueve las unidades ya confirmadas al
archivo canónico `alignment/{nt|ot}/{libro}/{libro}-reverse-links.json` con
estado humano `hand`. No repite ni infiere la alineación: materializa exactamente
los enlaces revisados. Una revisión posterior invalida el manifiesto del
capítulo y devuelve sus enlaces a `seeded-hand` hasta una nueva aprobación.
La aprobación del capítulo permite que el sitio web lo muestre como LPF, pero
no exporta a `cgv-data`, no escribe `done` ni sustituye la aprobación completa
del libro.

Antes de aprobar, una comprobación local sin costo verifica la cobertura de
todos los `sourceTokenIds`, rechaza identificadores desconocidos, aplica las
reglas mecánicas de precisión y comprueba que las unidades reproduzcan en el
mismo orden todas las palabras españolas y las mismas cursivas de palabras
suplidas. La puntuación no necesita formar unidades de alineación propias.
Esta comprobación se muestra mientras la persona edita y se repite en el
servidor al aprobar; nunca llama a un modelo ni adjudica significado.

Las aprobaciones nuevas registran la huella del español, de las unidades, del
paquete y de las reglas usadas para conservar procedencia. Las aprobaciones
anteriores quedan reconocidas mientras coincidan exactamente con el español
canónico: un cambio posterior de la huella del paquete no inicia por sí solo
otra llamada pagada ni exige una aprobación retroactiva. Una revisión
histórica puede señalar fallos mecánicos concretos para inspección humana, pero
no reabre capítulos enteros automáticamente.

Para corregir deliberadamente un versículo ya aprobado, la persona abre su
tarjeta y pulsa **Reabrir para revisión**. Esa acción local copia el español y
las unidades de la aprobación vigente a un borrador temporal; no llama a GPT,
no modifica todavía el texto canónico y permite cancelar conservando intacta
la aprobación anterior. Al aprobar la revisión, la mesa archiva la aprobación
reemplazada dentro del nuevo artefacto de procedencia. Si cambió el español o
alguna unidad, invalida la aprobación del capítulo; si cambió el español
canónico, también devuelve a `draft` las firmas aplicables de `STATUS.md`.
Después se vuelve a aprobar el capítulo completo.

El capítulo entra en `translation/` solamente con los candidatos que pasaron
la comprobación local y, cuando fue requerida, la auditoría de fidelidad; los
demás conservan el texto anterior y quedan en el informe como `HOLD`. Después una persona lee el capítulo completo para comprobar
continuidad, voz y fluidez. Ningún pase de modelo constituye aprobación humana.

La mesa nunca vuelve a preparar ni cobra por un versículo cuya aprobación
humana todavía coincide exactamente con el texto canónico. Un fallo de
auditoría se muestra con sus hallazgos y no puede aceptarse silenciosamente:
la persona corrige el texto o escribe su propia adjudicación y activa el
control explícito de anulación humana. La aplicación jamás redacta esa
adjudicación por la persona. La estimación previa distingue llamadas conocidas,
llamadas selectivas probables y el máximo posible de la ejecución.

Las unidades enlazadas que produce GPT pueden convertirse en semilla de
alineación. La persona debe abrir cada frase, comprobar cada enlace contra los
tokens visibles y pulsar **Confirmar frase completa**. Hasta entonces la
alineación sigue siendo semilla y `draft`.

No suavice. No fortalezca. No resuelva lo que el texto deja abierto.
No trabaje de memoria, de otra versión, ni desde la teología.
No simplifique una metáfora o imagen concreta convirtiéndola en su explicación.
Si el español puede decir la imagen de forma gramatical, consérvela; una nota
humana posterior puede explicarla, pero la traducción no debe borrarla.

Toda palabra o frase continua suplida en español sin una palabra ni una fuerza
gramatical correspondiente en la fuente se escribe entre asteriscos Markdown:
`*soy*`, `*son*`, `*y*`. La cursiva declara al lector que la expresión fue
suplida; nunca autoriza añadir un concepto. Una palabra que expresa persona,
definitud, tiempo, aspecto, forma verbal, sintaxis o fuerza discursiva de la fuente no
es «extra» solo porque no tenga token separado. Los mismos asteriscos deben
permanecer en el texto y en la unidad de alineación. La persona revisora
confirma explícitamente esta marcación antes de aprobar el versículo.

### Camino Cursor anterior (suspendido para el trabajo GPT)

Lo que sigue documenta el comando Cursor existente. No es el camino GPT
autorizado arriba y no debe mezclarse con él dentro de un capítulo. Se conserva
hasta que el ejecutor GPT tenga su propia prueba piloto y sustituya este tramo
de manera explícita.

#### Estaciones del camino anterior

| Orden | Quién | Cuándo |
| --- | --- | --- |
| 1 | paquete de fuente | siempre, un versículo |
| 2 | Cursor Auto redacta | siempre |
| 3 | lint local | siempre, sin modelo |
| 4 | Cursor Auto audita | si el lint pasó |
| 5 | GPT-5.6 Terra | solo si el versículo es cuestionable |
| 6 | Cursor Auto vuelve a auditar | solo el español que tocó Terra |
| 7 | Cursor Auto verifica el español | siempre; antes y después de Terra |

Pasa limpio: la auditoría de Auto no tiene fallos ni avisos, la comprobación
de español confirma gramática y fluidez, y el borrador no trae incertidumbre,
concepto añadido ni unidad descartada. Ese versículo no va a Terra.

Es cuestionable, y entonces entra Terra, cuando ocurre cualquiera de
estas cosas:

- el lint marca un fallo conocido (*vosotros*, *parir*, piedras duales
  hechas banquillo u otro anti-ejemplo del lint)
- la auditoría falla o avisa
- la comprobación de español detecta gramática, calco o fluidez deficiente
- el borrador trae incertidumbre, concepto añadido o unidad sin token

Si después de Terra el lint sigue fallando, o la segunda auditoría
tiene veredicto `fail`, el versículo queda apartado y el español
anterior permanece. Luego Auto verifica que el español sea actual y
legible. Una palabra que la auditoría de fuente deja pasar, como una
interjección arcaica, falla esa verificación. El versículo queda
apartado. La verificación no reescribe el verso: un candidato nuevo
que falla no se escribe, y una línea mala que ya está en el archivo
queda para el traductor. La nota queda en
`{libro}-{capítulo}-{versículo}.spanish-check.json`. Un `pass` de
fidelidad entra en el archivo solo si esa verificación pasa, aunque
traiga avisos; esos avisos quedan en la auditoría para la lectura
humana. Terra no se repite.

Una palabra que el hebreo no tiene, y que el español necesita para ser
oración, va en cursiva: *son*. El asterisco es la marca para el lector.
Una cópula marcada así no aparta el versículo.

Si el aviso es solo el número —un sustantivo singular y un participio
plural—, Terra elige el español gramatical. La elección queda en
`readerNote` del informe del capítulo, para la lectura humana.

Si el problema es el papel de la cláusula —quién actúa, o a qué nombre
rige una preposición—, Terra no lo toca. El versículo queda apartado
para el traductor, un versículo a la vez.

GPT y Grok no entran en este comando. El script anterior está en
`python3 tools/pipeline/run_chapter-old.py <libro> <capítulo>`.

### Cómo se corre

Un capítulo. El comando llama al CLI de Cursor: Auto audita, y Terra
repara una sola vez cuando el versículo es cuestionable. Recorre el
capítulo y escribe el español que pasó la segunda auditoría. Cuando
termina, una persona lee el capítulo y el informe, y aprueba.

```sh
python3 tools/pipeline/auto_pass.py exodo 1
python3 tools/pipeline/auto_pass.py exodo 1 --from 1 --to 5
```

Hace falta `agent` en el PATH, con sesión iniciada:

```sh
curl https://cursor.com/install -fsS | bash
agent login
agent models
```

`LBF_CURSOR_AUTO_MODEL` vale `auto` si no se define.
`LBF_CURSOR_POLISH_MODEL` vale `gpt-5.6-terra` si no se define. Si el
CLI rechaza ese id, use uno que liste `agent models`.

El español que ya está en `translation/` se audita. Un pase limpio se
queda. Un fallo, un aviso o español que no fluye va a Terra. Auto vuelve a auditar ese
español. El arreglo entra en el versículo cuando el veredicto es
`pass`. Si el veredicto es `fail`, o el lint sigue fallando, el
versículo queda en el informe y el español anterior permanece.

Para rehacer todo el texto existente del AT con Terra, incluso los versículos
que antes pasaron limpios, se usa:

```sh
python3 tools/pipeline/auto_ot.py --from-book genesis --from-chapter 1 --full
```

`--full` obliga a que cada versículo pase por Terra, pero no omite las
comprobaciones posteriores ni registra aprobación humana.

El informe queda en
`pipeline/{ot|nt}/{libro}/_logs/{libro}-{capítulo}.auto-pass.json`.
El comando no firma `STATUS.md`.

Si el versículo todavía no tiene español, Auto lo redacta y sigue el
mismo ciclo. Entra en el archivo cuando la auditoría lo acepta.

La cola de peticiones sigue disponible para contestar dentro del
editor, un JSON a la vez:

```sh
python3 tools/pipeline/run_chapter.py exodo 1
```

Ese script escribe el paquete y las peticiones en `pipeline/`. Cada
ítem de `{libro}-{capítulo}.queue.json` trae `model`, `request` y
`reply`. `cursor-auto` lo responde Cursor Auto. `sonnet` lo responde
Sonnet. El objeto JSON se escribe en `reply` y se vuelve a correr el
mismo comando. `run_book.py` hace lo mismo, capítulo por capítulo.
`finish_book_apply.py` copia los `passed` de esa cola al archivo del
libro. El comando de arriba es el que termina el capítulo solo.

Formato del archivo:

```markdown
# Tito

## Capítulo 1

### 1:1

Pablo, siervo de Dios…
```

Un versículo, un encabezado `### capítulo:versículo`. Un archivo por
libro.

### Español que ya está en translation/

```sh
python3 tools/pipeline/auto_pass.py exodo 1
```

Ese es el comando. Audita el texto del archivo, manda a Sonnet los
fallos y los avisos, vuelve a auditar, y escribe los arreglos con
veredicto `pass`.

`audit_translation.py` solo escribe las peticiones de auditoría para
contestarlas a mano dentro del editor. No repara.

## Alinear

La alineación es un mapa hecho a mano, un capítulo a la vez.

1. Trabajar desde la columna TR (NT) o OSHB (AT) declarada.
2. Mapear cada unidad española a los tokens de fuente, o dejar una razón explícita de no cubierto.
3. Guardar un solo archivo: `alignment/{nt|ot}/{libro}/{libro}-reverse-links.json`.

Prohibido:

- zip automático de un libro entero
- `gloss-match` / gloss DP presentado como alineación
- `auto-zip` presentado como terminado
- numeración masorética como etiqueta del trabajo

`method` debe ser `hand` (o una razón explícita de no cubierto).
Cero `auto-zip`. Cero `gloss-match`. Cero frases sin caminar presentadas como listas.
Además, la frase debe tener estado humano `hand`, `manual` o
`manual-realign`. `seeded-hand` sigue siendo una semilla, no una revisión
humana, aunque sus unidades lleven `method: hand`.

Tito hoy tiene 72 frases `auto-zip`. Eso no es alineación terminada.

## Registro

`STATUS.md` guarda las palabras `none`, `draft`, `ready` y `done`.
Ese archivo no es el procedimiento. `tools/verify.py` no juzga el
español: si se corre, mira si el archivo está completo.
`tools/status.py` no escribe estados.

`ready` en esa tabla solo quiere decir que `verify.py` pasó.
`done` solo lo escribe una persona, con nombre y fecha. Ningún modelo
lo infiere. El publicador, más abajo, todavía lee esa fila. Aceptar
un versículo es la auditoría de Auto, y Sonnet cuando hizo falta.

## Proceso en Translator

Translator no reemplaza `tools/pipeline/`. La secuencia de abajo es la
entrega del libro en la aplicación, no la manera de redactar el español.

Translator presenta una sola secuencia por libro:

```text
traducir → verificar → aprobación humana → alinear → verificar → aprobación humana → revisar y commit → exportar → preparar rama → push y merge del PR
```

El trabajo frase por frase permanece en la vista de traducción. **Terminar
libro** abre una vista final separada para verificación, firmas, commit,
exportación y entrega al publicador; el flujo final no ocupa el espacio de edición de frases.

La vista final comprueba por separado el repositorio fuente: actualiza solo
`origin/main`, muestra si la rama local está adelantada, atrasada o divergente,
y compara el español, la alineación y la fila de aprobación del libro con
GitHub. Nunca fusiona, reescribe ni empuja ramas automáticamente. Un commit
local no actualiza el sitio LPF: la persona debe reconciliar las ramas cuando
sea necesario y empujar sus cambios. Después debe terminar correctamente el
despliegue de Pages. Publicar en `cgv-data/main` es una entrega distinta y no
empuja `Biblia-LBF` ni reconstruye por sí solo el Reader.

Solo la acción siguiente queda habilitada. Los botones de verificación llaman
a `tools/verify.py`; no duplican sus reglas. Las aprobaciones exigen `ready`,
nombre y confirmación humana, y escriben solamente la fila canónica del libro
en `STATUS.md`. Editar el español borra las firmas de traducción y alineación;
editar los enlaces borra la firma de alineación. **Revisar y commit** muestra
la lista exacta de archivos del libro, vuelve a ejecutar `tools/status.py` y
requiere confirmación humana. Solo entonces crea un commit con la traducción,
el directorio de alineación y la fila de ese libro en `STATUS.md`; nunca incluye
filas pendientes de otros libros ni trabajo ya preparado en el índice. Exportar
llama únicamente a `tools/export.py` y conserva todas sus negativas. **Preparar
rama del publicador** requiere otra confirmación explícita y llama únicamente a
`tools/publish.py`; crea la rama local, pero nunca usa `--push` ni abre el PR.
Translator no llama a ese estado «publicado»: el paso siguiente permanece
abierto hasta que la rama se empuje y el PR se fusione en `cgv-data/main`.

En la etapa de alineación, **Continuar alineación** abre la primera frase no
confirmada. Revise cada unidad contra los tokens de fuente, corrija cualquier
enlace incorrecto y pulse **Confirmar frase completa**. Esa acción humana marca
como `hand` solamente las unidades visibles y el estado de esa frase, y avanza a la
siguiente; nunca confirma un libro entero ni ejecuta autoalineación.

Las superficies canónicas de alineación contienen solamente palabras. La
puntuación y los signos de apertura o cierre permanecen exclusivamente en el
texto español. Al promover una aprobación, Team Desk elimina también los
asteriscos de formato y divide una unidad en tramos léxicos cuando entre sus
palabras hay puntuación; cada tramo conserva los mismos `sourceTokenIds` y sus
posiciones abarcan únicamente las palabras correspondientes.

## Publicar

Publicar no es marcar `done`. Publicar es posterior:

```text
Biblia-LBF → validar → revisar y commit → exportar → PR del publicador → cgv-data
```

Son dos pasos. Primero exportar:

```sh
python3 tools/export.py filipenses
```

Eso escribe el paquete en `/tmp/lbf-export/`. No copie esos archivos a un
árbol local de `cgv-data`.

`export.py` se niega si el libro no está `done` y firmado, o si el texto, la
alineación o la fila de `STATUS.md` de ese libro no están *commiteados*. Un
`sourceCommit` debe nombrar un *commit* que contenga el trabajo, así que la
negativa llega antes de escribir el paquete, no después de intentar publicarlo.

Después publicar. `tools/publish.py` es el publicador:

```sh
python3 tools/publish.py filipenses --data-repo ../cgv-data
```

Eso corta la rama `lbf-<libro>-<fecha>` desde `origin/main` y hace un solo
*commit* con dos archivos:

| Archivo | Destino en `cgv-data` |
| --- | --- |
| `<libro>.lbf.md` | `bibles/LBF/<libro>.lbf.md` |
| `<libro>.alignment.json` | `bibles/LBF/alignments/<libro>.alignment.json` |

`<libro>` en la entrada del comando es el identificador de la fuente. Si un
libro tiene un identificador de consumidor ya establecido distinto, la única
correspondencia autorizada vive en `tools/consumer_books.json`. El exportador
usa el identificador de consumidor en los nombres del paquete y en `bookId`,
pero conserva el identificador y las rutas de la fuente en la procedencia. El
publicador resuelve la misma correspondencia para las rutas de destino. Nunca
se renombran esos archivos a mano.

Una migración correctiva explícita puede retirar un par generado anteriormente
bajo el identificador equivocado mientras publica el par canónico:

```sh
python3 tools/publish.py titus --data-repo ../cgv-data \
  --cleanup-mispublished-source-id
```

Ese modo exige una correspondencia declarada, valida la procedencia completa
de los dos alias y se niega a continuar si el *commit* no cambia exactamente
los cuatro caminos esperados. No es el camino normal de publicación y no
autoriza borrar ni mover artefactos manualmente.

El *commit* se hace en un `git worktree` temporal. Su copia de trabajo de
`cgv-data` no se toca: no cambia de rama y sus archivos sucios no entran.

Sin `--push` no empuja nada. Le imprime la rama, el *commit* y el enlace para
abrir el *pull request*. Revise el `--stat` antes de empujar.

`publish.py` se niega si:

- el libro no está `done` y firmado en `STATUS.md`
- el texto, la alineación o la fila de `STATUS.md` de ese libro no están
  *commiteados* — `export.py` ya lo comprueba; `publish.py` lo vuelve a comprobar
- el paquete no coincide con `HEAD` — reexporte
- la alineación cambió después de exportar — la firma ya no la ata
- `tools/status.py` falla
- la rama ya existe
- el `--data-repo` no tiene *commits*, o su `origin` no es `cgv-data`

Ese último caso importa: un `git init` vacío llamado `cgv-data` acepta
archivos y no publica nada.

Este repositorio no importa texto desde `cgv-data`.

### Sitio web de LPF

El sitio web no usa `cgv-data`. GitHub Pages lo compila directamente desde
`translation/`, `STATUS.md`, los manifiestos de Team Desk y el alineamiento
canónico de este repositorio. Por eso puede mostrar el trabajo más reciente
antes de que el libro esté terminado.

Un capítulo aprobado se muestra como LPF, sin etiqueta de capítulo. Los demás
capítulos llevan `Solo borrador`. Mientras traducción y alineamiento del libro no
estén ambas en `done`, todas sus páginas conservan `Libro sin terminar`. Esto es
estado del sitio, no una publicación del reader app ni una exportación a
`cgv-data`.

Translator presenta este publicador como su último paso. La app no vuelve a
implementar la publicación: entrega el libro y la ruta de la copia existente de
`cgv-data` a `tools/publish.py`, muestra su salida y se detiene después del
commit local. Ese resultado se etiqueta **rama preparada**, nunca **publicado**.
La app muestra el comando de `push` y el enlace del PR como pasos humanos
pendientes, y solo presenta la publicación como completa cuando el mismo
`sourceCommit` está presente en `cgv-data/main`. La validación de estado se
limita al libro seleccionado; trabajo pendiente de otro libro no bloquea su
publicación.

## Lo que este flujo no es

No es `STATUS.md` ni `tools/verify.py`.
No es GPT ni Grok. Ese camino es `run_chapter-old.py`.
No es Sonnet en cada versículo.
No es una máquina de aprobaciones por verso.
No es un segundo corpus bajo `apps/translator/`.
No es un zip generado por un modelo.
