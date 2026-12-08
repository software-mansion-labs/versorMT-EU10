# Software Mansion AI License

Version 1.0, December 2026

*This License is derived from the Apache License, Version 2.0 (January 2004), published by the Apache Software Foundation. It has been substantially modified, including by a commercial-use restriction for entities above a revenue threshold and by attribution requirements. It is not the Apache License, and the Apache Software Foundation is not affiliated with it or with Software Mansion S.A.*

## TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

### 1. Definitions.

"License" shall mean the terms and conditions for use, reproduction, and distribution as defined by Sections 1 through 14 of this document.

"Licensor" shall mean the copyright owner or entity authorized by the copyright owner that is granting the License.

"Control" shall mean, with respect to an entity, (i) ownership, directly or indirectly, of more than fifty percent (50%) of its voting securities or other voting interests, or (ii) the power, directly or indirectly, to appoint or remove a majority of its board of directors or equivalent governing body; "Controls" and "Controlled" have corresponding meanings. A person does not Control an entity merely by holding a minority interest, or by holding customary investor protections such as veto rights over fundamental matters, a minority of the board seats, or a board observer seat.

"Group" shall mean a person (an individual or an entity) together with all entities that Control that person, are Controlled by that person, or are under common Control with that person.

"Legal Entity" shall mean the union of the acting entity and the other members of its Group.

"You" (or "Your") shall mean an individual or Legal Entity exercising permissions granted by this License.

"Source" form shall mean the preferred form for making modifications, including but not limited to software source code, documentation source, and configuration files.

"Object" form shall mean any form resulting from mechanical transformation or translation of a Source form, including but not limited to compiled object code, generated documentation, and conversions to other media types.

"Work" shall mean any work of authorship, whether in Source or Object form, that Licensor makes available under the License, as indicated by a copyright notice, or a notice stating that it is licensed under this License, that is included in or attached to the work or to the repository, model card, dataset card, or documentation that accompanies it. The Work includes any machine-learning model, dataset, benchmark, or other collection of data so made available (including weights and parameters, annotations, labels, metadata, splits, and evaluation code), and any accompanying code, configuration files, and documentation. Where Licensor makes several works available under this License, this License applies to each of them separately.

"Derivative Works" shall mean any work, whether in Source or Object form, that is based on (or derived from) the Work and for which the editorial revisions, annotations, elaborations, or other modifications represent, as a whole, an original work of authorship. For the purposes of this License, Derivative Works shall not include works that remain separable from, or merely link (or bind by name) to the interfaces of, the Work and Derivative Works thereof, except for the works listed in the next sentence. By agreement of the parties, and whether or not it would be a derivative work under applicable law, each of the following is a Derivative Work for the purposes of this License, notwithstanding the limits in the preceding sentences: (i) a model that is fine-tuned, adapted, quantized, pruned, merged, or otherwise modified from a Work that is a model, or whose weights are initialized from or computed from the weights of such a Work, including any adapter, low-rank adaptation (LoRA), or delta weights that are made to be applied to it; (ii) a dataset or benchmark that is a subset, extension, translation, relabeling, augmentation, or other modification of a Work that is a dataset or benchmark, or that reproduces or is derived from a substantial part of its contents or annotations; and (iii) a "Distilled Model", meaning a model that is trained, in whole or in part, on the logits, intermediate representations, or Outputs of a Work that is a model (or of a Derivative Work that is a model), where a purpose of the training is to approximate or reproduce the capabilities or behavior of that Work, assessed objectively from the circumstances (including the training objective, the data selected, and the documentation) and not from stated intent alone. The incidental presence of Outputs in a large corpus that was not selected or filtered to include them does not make a model a Distilled Model. A model that is merely trained, fine-tuned, or evaluated using a Work that is a dataset or benchmark is not, for that reason alone, a Derivative Work of it, but Sections 10 and 11 apply to that use.

"Contribution" shall mean any work of authorship, including the original version of the Work and any modifications or additions to that Work or Derivative Works thereof, that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner. For the purposes of this definition, "submitted" means any form of electronic, verbal, or written communication sent to the Licensor or its representatives, including but not limited to communication on electronic mailing lists, source code control systems, and issue tracking systems that are managed by, or on behalf of, the Licensor for the purpose of discussing and improving the Work, but excluding communication that is conspicuously marked or otherwise designated in writing by the copyright owner as "Not a Contribution."

"Contributor" shall mean Licensor and any individual or Legal Entity on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work.

"Annual Revenue" shall mean, for a person, the sum of the gross revenue of every member of that person's Group for that member's Measurement Period, from all sources and in all lines of business and not only revenue connected with the Work, after eliminating amounts received from or paid to other members of the same Group. For this purpose: (i) the gross revenue of a business is its total revenue before deducting any costs or expenses, as reported under the accounting standards that apply to it, and excludes the proceeds of equity investment, loans, and other financing; (ii) the gross revenue of an individual is the individual's gross receipts from business, professional, or self-employment activities, and excludes wages and salary received as an employee; and (iii) the gross revenue of a governmental body, educational institution, or non-profit organization is its total operating income, including appropriations, grants, tuition, fees, and donations, and excludes the proceeds of borrowing. Amounts in other currencies are converted into United States dollars at the average exchange rate for the relevant Measurement Period, as published by a recognized central bank or financial institution.

"Measurement Period" shall mean, for a member of a Group, its most recently completed fiscal year or, if it has no fiscal year, its most recent twelve (12) full calendar months. A member that has not yet completed a fiscal year (or, if it has none, twelve (12) full calendar months) has no Measurement Period and contributes no revenue to Annual Revenue until it has one.

"Revenue Threshold" shall mean US$1,000,000 (one million United States dollars).

"Restricted Entity" shall mean any You whose Annual Revenue exceeds the Revenue Threshold, as provided in Section 10(e).

"Commercial Use" shall mean any exercise of rights under this License, including running, hosting, training, fine-tuning, evaluating, benchmarking, or otherwise using the Work or a Derivative Work, that is:

> (a) part of, or in support of, a product or service that You or anyone else provides to third parties in exchange for a fee or other consideration, or that is otherwise monetized (for example through subscriptions, advertising, or data licensing);
>
> (b) carried out in the course of the operations of a for-profit business, including use in internal tools, process automation, or by employees or contractors in the course of their work; or
>
> (c) the provision of the Work or a Derivative Work, or of access to either (including hosting, API access, data licensing, or fine-tuning, deployment, or integration services), to third parties in exchange for a fee or other consideration.

Commercial Use does not include: (i) personal use that is not connected to any business or revenue-generating activity; (ii) academic or scientific research and teaching, including publication of the results, so long as the research is not carried out to develop or improve a product or service for commercial offering; or (iii) evaluation or testing of the Work for up to thirty (30) days solely to decide whether to adopt it or to request a Commercial License, without production use and without exposing the Work or its Outputs to Your customers or other third parties.

"Commercial License" shall mean a separate written agreement, signed or electronically accepted by Licensor, that expressly permits Commercial Use by a Restricted Entity.

"Output" shall mean content generated by operating a Work that is a model, or a Derivative Work that is a model.

"Attribution Notice" shall have the meaning given in Section 11.

### 2. Grant of Copyright and Database Right License.

Subject to the terms and conditions of this License, including Sections 10 and 11, each Contributor hereby grants to You a worldwide, non-exclusive, no-charge, royalty-free copyright license, together with a license under any database right held by such Contributor in the Work (such as the right under EU Directive 96/9/EC that protects the investment made in compiling a database), revocable only as provided in Section 12, to reproduce, extract, re-utilize, prepare Derivative Works of, publicly display, publicly perform, and distribute the Work and such Derivative Works in Source or Object form. Recipients of the Work or a Derivative Work receive their licenses to the Work directly from Licensor and each other Contributor, on the terms of this License, as provided in Section 4(a), and You may not sublicense the Work on any other terms.

### 3. Grant of Patent License.

Subject to the terms and conditions of this License, including Sections 10 and 11, each Contributor hereby grants to You a worldwide, non-exclusive, no-charge, royalty-free patent license, revocable only as provided in this section and in Section 12, to make, have made, use, offer to sell, sell, import, and otherwise transfer the Work, where such license applies only to those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted. If You institute patent litigation against any entity (including a cross-claim or counterclaim in a lawsuit) alleging that the Work or a Contribution incorporated within the Work constitutes direct or contributory patent infringement, then any patent licenses granted to You under this License for that Work shall terminate as of the date such litigation is filed.

### 4. Redistribution.

You may reproduce and distribute copies of the Work or Derivative Works thereof in any medium, with or without modifications, and in Source or Object form, provided that You meet the following conditions:

> (a) You must give any other recipients of the Work or Derivative Works a copy of this License, and must make clear that they receive their rights in the Work directly from Licensor and each other Contributor under this License, including Section 10; and
>
> (b) You must cause any modified files to carry prominent notices stating that You changed the files; and
>
> (c) You must retain, in the Source form of any Derivative Works that You distribute, all copyright, patent, trademark, and attribution notices from the Source form of the Work, excluding those notices that do not pertain to any part of the Derivative Works; and
>
> (d) If the Work includes a "NOTICE" text file as part of its distribution, then any Derivative Works that You distribute must include a readable copy of the attribution notices contained within such NOTICE file, excluding those notices that do not pertain to any part of the Derivative Works, in at least one of the following places: within a NOTICE text file distributed as part of the Derivative Works; within the Source form or documentation, if provided along with the Derivative Works; or, within a display generated by the Derivative Works, if and wherever such third-party notices normally appear. The contents of the NOTICE file are for informational purposes only and do not modify the License, except that Section 11 gives effect to the name of the Work and the form of the Attribution Notice that the NOTICE file specifies. You may add Your own attribution notices within Derivative Works that You distribute, alongside or as an addendum to the NOTICE text from the Work, provided that such additional attribution notices cannot be construed as modifying the License; and
>
> (e) You must comply with the attribution requirements of Section 11.

You may add Your own copyright statement to Your modifications and may provide additional or different license terms and conditions for use, reproduction, or distribution of Your modifications, or for any such Derivative Works as a whole, provided that (i) Your use, reproduction, and distribution of the Work otherwise complies with the conditions stated in this License, and (ii) such additional or different terms do not grant any rights in the Work beyond those granted by this License and do not remove, waive, or relax any restriction or condition of this License, including Sections 10 and 11. Derivative Works remain subject to this License as to the Work they contain.

### 5. Submission of Contributions.

Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License, without any additional terms or conditions. Notwithstanding the above, nothing herein shall supersede or modify the terms of any separate license agreement you may have executed with Licensor regarding such Contributions.

### 6. Trademarks.

This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor, except (i) as required by Section 11, and (ii) as required for reasonable and customary use in describing the origin of the Work and reproducing the content of the NOTICE file.

### 7. Disclaimer of Warranty.

Unless required by applicable law or agreed to in writing, Licensor provides the Work (and each Contributor provides its Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied, including, without limitation, any warranties or conditions of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE. You are solely responsible for determining the appropriateness of using or redistributing the Work and assume any risks associated with Your exercise of permissions under this License.

### 8. Limitation of Liability.

In no event and under no legal theory, whether in tort (including negligence), contract, or otherwise, unless required by applicable law (such as deliberate and grossly negligent acts) or agreed to in writing, shall any Contributor be liable to You for damages, including any direct, indirect, special, incidental, or consequential damages of any character arising as a result of this License or out of the use or inability to use the Work (including but not limited to damages for loss of goodwill, work stoppage, computer failure or malfunction, or any and all other commercial damages or losses), even if such Contributor has been advised of the possibility of such damages.

### 9. Accepting Warranty or Additional Liability.

While redistributing the Work or Derivative Works thereof, You may choose to offer, and charge a fee for, acceptance of support, warranty, indemnity, or other liability obligations and/or rights consistent with this License. However, in accepting such obligations, You may act only on Your own behalf and on Your sole responsibility, not on behalf of any other Contributor, and only if You agree to indemnify, defend, and hold each Contributor harmless for any liability incurred by, or claims asserted against, such Contributor by reason of your accepting any such warranty or additional liability.

### 10. Commercial Use Restriction.

> (a) **Restricted Entities.** Notwithstanding anything else in this License, if You are a Restricted Entity, You may not engage in Commercial Use of the Work or any Derivative Work, and may not authorize or permit anyone else to do so on Your behalf or for Your benefit, unless You first have obtained a Commercial License. To request a Commercial License, contact Licensor at ai@swmansion.com. Licensor may grant or decline any request in its sole discretion and on any terms it chooses. Nothing in this License obliges Licensor to grant a Commercial License.
>
> (b) **Other uses.** This Section 10 does not restrict a Restricted Entity from uses of the Work that are not Commercial Use. Those uses remain subject to the other terms of this License, including Section 11. If You are not a Restricted Entity, You may engage in Commercial Use under this License, subject to its other terms.
>
> (c) **No circumvention.** You may not do indirectly what this Section prohibits directly. For example, You may not have an affiliate, contractor, hosting provider, or other third party run, host, or operate the Work or a Derivative Work for Your dedicated use or benefit, and You may not divide, restructure, or transfer revenue or operations in order to avoid being a Restricted Entity. This does not prevent a person that is not itself a Restricted Entity from using the Work for its own account under this License.
>
> (d) **End users.** A person who merely uses a product or service built on the Work that is provided by someone else, and who does not receive a copy of the Work or a Derivative Work in a form that allows it to be run or modified, is not exercising rights under this License and is not subject to this Section 10 by reason of that use.
>
> (e) **Changes in status.** Whether You are a Restricted Entity is determined by Your Annual Revenue for Your most recently completed Measurement Period, and is reassessed each time a new Measurement Period is completed. If Your Annual Revenue first exceeds the Revenue Threshold, You become a Restricted Entity on the date that is thirty (30) days after the last day of the Measurement Period (or, where members of Your Group have different Measurement Periods, the latest-ending one) used to determine that Annual Revenue, and Section 10(a) applies to You from that date. Before that date You must either obtain a Commercial License or stop all Commercial Use. If Your Annual Revenue for a later Measurement Period does not exceed the Revenue Threshold, You cease to be a Restricted Entity on the day after the last day of that Measurement Period. This Section 10 applies only to Commercial Use on or after the date You become a Restricted Entity. Commercial Use that complied with this License before that date remains lawful, but Commercial Use on or after that date, including the continued operation of a product or service built before that date, requires a Commercial License. Recipients who lawfully received copies from You before that date keep their own licenses as provided in Section 12(c).
>
> (f) **Confirmation.** No more than once in any twelve (12) month period, and on reasonable written request from Licensor, You will confirm in writing, through an authorized officer where You are an entity, whether You are a Restricted Entity. Licensor will keep the information confidential and use it only to determine compliance with this License.
>
> (g) **Outputs.** Licensor claims no ownership of Outputs. This Section 10 restricts Your use of the Work and Derivative Works, not Your use of Outputs generated in compliance with this License. Outputs are not themselves Derivative Works, but training a Distilled Model is governed by this License as stated in the definition of Derivative Works. You may not generate Outputs, or provide Outputs or access to the Work to others, for the purpose of enabling any person to train a Distilled Model other than in compliance with this License. This License is a contract that binds only those who accept it: it does not bind a person who receives Outputs but has not accepted this License, and Licensor claims no right under it against that person.

### 11. Attribution.

In addition to the notice requirements of Section 4:

> (a) **Attribution Notice.** The "Attribution Notice" is the form of attribution that the NOTICE file included with the Work specifies. If the NOTICE file specifies none, the Attribution Notice consists of a verb phrase that You choose in good faith as the most accurate description of Your use ("Built with" for a Derivative Work or a product or service that incorporates the Work, "Trained on" where You trained a model using the Work, "Evaluated on" where You evaluated a model using the Work, or "Derived from" for any other Derivative Work), followed by the name of the Work as given in its NOTICE file or documentation (such as a model card or dataset card), the words "by Software Mansion S.A.", and a link to [ai.swmansion.com](https://ai.swmansion.com).
>
> (b) **When attribution is required.** You must give the Attribution Notice, in the manner stated below, whenever You:
>
> > (i) distribute the Work or a Derivative Work: include the Attribution Notice and a copy of this License prominently in the accompanying README, model card, or documentation;
> >
> > (ii) make the Work, a Derivative Work, or their functionality available to third parties as part of a product or service (for example a website, application, API, or hosted service): display the Attribution Notice where users can reasonably see it, such as the product's "About" or credits page, its documentation, or the place in its interface where information about the technology or sources used normally appears;
> >
> > (iii) publicly publish a paper, article, benchmark, report, or announcement that describes results obtained using the Work or a Derivative Work: include the Attribution Notice, or an equivalent citation of the Work and Licensor that includes the link given in the Attribution Notice (if any), in the text or references; or
> >
> > (iv) distribute or make available to third parties a model, or a product or service that uses a model, that was trained, fine-tuned, or evaluated using the Work: include the Attribution Notice, using the wording that Section 11(a) provides for that use (such as "Trained on" or "Evaluated on"), in the model card or equivalent documentation.
>
> (c) **Derivative models.** If You distribute or make available a Derivative Work that is itself a model, its name must begin with the name of the Work from which it is derived, as given in that Work's NOTICE file or documentation, and its model card or equivalent documentation must state that it is a modified version that is not provided or endorsed by Licensor (unless Licensor has provided or endorsed it). If it is derived from more than one Work, its name must begin with the name of at least one of them. If another license that applies to a Work from which it is derived also requires its name to begin with a particular name, it is enough that its name begins with that other name and includes the name of the Work immediately after it.
>
> (d) **No endorsement.** Attribution must not state or imply that Licensor endorses, sponsors, or is affiliated with You or Your products or services. Using the name and giving the statement required by Section 11(c) is not a breach of this Section 11(d).
>
> (e) **Use of marks.** Licensor grants You a limited, non-exclusive, non-transferable, royalty-free license to use Licensor's names and marks, including the name of the Work, solely to the extent needed to comply with this Section 11, and subject to Section 11(d). If the use of a name or mark is found to infringe the rights of a third party, or becomes unlawful, Licensor may withdraw this license as to that name or mark by notice given in the manner described in Section 12(b). From then on it is enough to give the Attribution Notice with any replacement identification of the Work that Licensor gives, without using that name or mark in the name of a Derivative Work.

### 12. Termination.

> (a) **Termination for breach.** If You breach this License, Your rights terminate automatically on the date of the breach, as follows and subject to Section 12(b): (i) a breach of Section 10(a) terminates Your rights to engage in Commercial Use, but does not affect Your rights to make uses that are not Commercial Use under Section 10(b), which remain subject to the other terms of this License; and (ii) a breach of any other term, including Section 10(c), Section 10(f), Section 11, or Section 13(a), terminates all rights granted to You under this License.
>
> (b) **Cure and reinstatement.** The "Cure Period" is the thirty (30) days beginning on the earlier of the date You first become aware of a breach and the date Licensor gives You notice of it. Licensor may give notice by any reasonable means, including by email to an address You have provided, by a message in the repository or on the page from which You obtained the Work, or by a public notice there that identifies the breach. Your rights are reinstated if You cure the breach within the Cure Period; a cure made before any notice is given counts. To cure a breach of Section 10(a), You must cease the unlicensed Commercial Use and, if You wish to continue, obtain a Commercial License. To cure any other breach, You must correct it (for example, by adding or correcting a missing Attribution Notice). Reinstatement after a breach of Section 10(a) takes effect from the date of cure and does not waive any claim of Licensor arising from the Commercial Use made during the breach. Reinstatement after any other breach takes effect retroactively, as if Your rights had not terminated. If You do not cure within the Cure Period, the termination is permanent as to that breach unless Licensor agrees otherwise in writing. If You commit a material breach of the same provision within twelve (12) months after a cure, Your rights terminate permanently, without a further opportunity to cure, unless Licensor agrees otherwise in writing. A breach is material for this purpose if it is deliberate or reckless, or is a breach of Section 10(a) or Section 13(a); an inadvertent error in the form or placement of an Attribution Notice or other notice that You corrected within the Cure Period is not material.
>
> (c) **Effect on recipients.** Termination of Your rights does not terminate the license of any person who received the Work or a Derivative Work from You before the termination, so long as that person complies with this License. Those persons hold their licenses to the Work directly from Licensor and each other Contributor.
>
> (d) **Survival.** Subject to Section 12(a)(i) and Section 12(c), on termination You must cease all use, reproduction, and distribution that the terminated rights covered. Sections 6, 7, 8, 9, 10(f), 12, 13, and 14, Section 11 as to copies of the Work and Derivative Works that You distributed or made available before termination, and any right or liability accrued before termination, survive termination.

### 13. Copyright Compliance and Third-Party Materials.

> (a) **No infringing use.** You may not use the Work or any Derivative Work to infringe, or knowingly to facilitate the infringement of, the copyright or related rights of any third party. This includes deliberately prompting or configuring the Work or a Derivative Work in order to generate Outputs that reproduce protected works in violation of applicable law. It also includes extracting and redistributing third-party materials contained in the Work in violation of their licenses.
>
> (b) **Third-party materials.** The Work may contain, or may have been developed using, third-party materials that are made available under their own licenses (for example, Creative Commons licenses). Licensor claims no rights in those materials, and this License applies to the Work only to the extent of the rights that Licensor and other Contributors hold in it, such as rights in the selection, arrangement, annotation, and curation of its contents and any database right. A person who obtains an individual third-party item from the Work may use that item under the terms of its own license, including for Commercial Use and even if that person is a Restricted Entity, and Section 10 does not restrict that use, provided that the person uses the item itself, without the annotations, labels, and other additions made by Licensor or other Contributors, and does not extract or re-utilize a substantial part of the Work. Extracting or re-utilizing the Work as a collection, or a substantial part of it, or those annotations, labels, and additions, remains subject to this License, including Section 10. Nothing in this License grants any right in third-party materials, and You remain responsible for complying with the terms that apply to them, including their attribution requirements. Information about the principal data sources used to develop the Work is provided in the documentation and NOTICE file accompanying the Work.

### 14. Acceptance and General Terms.

> (a) **Acceptance.** By using, reproducing, modifying, distributing, or otherwise exercising any right under this License, You accept and agree to it. If You act on behalf of a company, organization, or other entity, You represent that You are authorized to bind it, and "You" includes that entity.
>
> (b) **Copyright license and contract.** This License is intended to operate as a copyright license and, to the extent that any part of the Work or its use is not protected by copyright or other intellectual property rights, as a contract, in each case to the extent permitted by applicable law. The contract fallback does not extend to third-party materials as described in Section 13(b), and does not restrict any use that a person is entitled to make of them under their own license or applicable law.
>
> (c) **Commercial License prevails.** If You have a Commercial License, its terms prevail over this License for the uses it covers.
>
> (d) **Reservation of rights.** All rights not expressly granted by this License are reserved by Licensor.
>
> (e) **Severability and waiver.** If any provision of this License is held unenforceable, it will be enforced to the maximum extent permitted, and the remaining provisions stay in effect. Licensor's failure to enforce any provision is not a waiver of it.

END OF TERMS AND CONDITIONS
